from neqsim.process.unitop import unitop
from neqsim.thermo import fluid
from neqsim import jneqsim
from jpype import JClass, JOverride
import pytest


class ExampleCompressor(unitop):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.inputstream = None
        self.outputstream = None

    def setInputStream(self, stream):
        self.inputstream = stream
        self.outputstream = stream.clone()

    def getOutputStream(self):
        return self.outputstream

    @JOverride
    def run(self, id=None):
        """Doubles the input stream pressure and updates the output stream."""
        # Get the current input stream's fluid
        fluid2 = self.inputstream.getFluid().clone()
        fluid2.setPressure(self.inputstream.getPressure() * 2.0)
        self.getOutputStream().setFluid(fluid2)
        self.getOutputStream().run()


def test_addPythonUnitOp():
    fluid1 = fluid("srk")  # create a fluid using the SRK-EoS
    fluid1.setTemperature(30.0, "C")
    fluid1.setPressure(1.0, "bara")
    fluid1.addComponent("n-pentane", 1.0, "kg/sec")
    fluid1.addComponent("n-hexane", 1.0, "kg/sec")
    fluid1.setMixingRule(2)

    stream1 = jneqsim.process.equipment.stream.Stream("stream 1", fluid1)
    stream1.setFlowRate(30000, "kg/hr")

    uop = ExampleCompressor(name="compressor 1")
    uop.setName("example operation 1")
    uop.setInputStream(stream1)

    oilprocess = jneqsim.process.processmodel.ProcessSystem()
    oilprocess.add(stream1)
    oilprocess.add(uop)

    oilprocess.run()

    # The outputstream gets the doubled pressure after run()
    assert uop.getOutputStream().getPressure() == 2 * stream1.getPressure()


class PythonStage(unitop):
    """One inlet and outlet, with no custom graph methods."""

    def __init__(self, inlet, name="Python stage"):
        super().__init__()
        self.setName(name)
        self.inlet = inlet
        self.outlet = inlet.clone(f"{name} outlet")

    @JOverride
    def run(self, cid=None):
        gas = self.inlet.getThermoSystem().clone()
        gas.setPressure(100.0, "bara")
        gas.setTemperature(385.0, "K")
        jneqsim.thermodynamicoperations.ThermodynamicOperations(gas).TPflash()
        gas.init(3)
        self.outlet.setThermoSystem(gas)
        self.outlet.run(cid)


def _feed():
    gas = jneqsim.thermo.system.SystemSrkEos(298.15, 40.0)
    gas.addComponent("methane", 0.9)
    gas.addComponent("CO2", 0.1)
    gas.setMixingRule("classic")
    feed = jneqsim.process.equipment.stream.Stream("Feed gas", gas)
    feed.setFlowRate(3.0, "MSm3/day")
    feed.run()
    return feed


def _first_run(optimized):
    feed = _feed()
    stage = PythonStage(feed)
    cooler = jneqsim.process.equipment.heatexchanger.Cooler("Aftercooler", stage.outlet)
    cooler.setOutTemperature(30.0, "C")
    process = jneqsim.process.processmodel.ProcessSystem()
    process.setUseOptimizedExecution(optimized)
    for unit in (feed, stage, cooler):
        process.add(unit)
    process.run()
    if optimized:
        assert [unit.getName() for unit in process.getTopologicalOrder()] == [
            "Feed gas",
            "Python stage",
            "Aftercooler",
        ]
    return cooler.getDuty()


def test_first_run_matches_sequential_cooling():
    expected = _first_run(False)
    assert expected < 0
    for _ in range(3):
        assert abs(_first_run(True) - expected) < 1e-6 * abs(expected)


def test_stream_aliases_and_rebinding():
    unit = ExampleCompressor("stage")
    assert unit.getInletStreams().isEmpty()
    assert unit.getOutletStreams().isEmpty()
    for feed in (_feed(), _feed().clone("replacement")):
        unit.setInputStream(feed)
        assert list(unit.getInletStreams()) == [feed]
        assert list(unit.getOutletStreams()) == [unit.outputstream]
    unit.inlet = "not a stream"
    assert list(unit.getInletStreams()) == [unit.inputstream]


def test_explicit_connections_take_precedence():
    class MultipleFeeds(PythonStage):
        @JOverride
        def getInletStreams(self):
            from jpype import JClass

            streams = JClass("java.util.ArrayList")()
            streams.add(self.inlet)
            streams.add(self.second)
            return streams

    stage = MultipleFeeds(_feed())
    stage.second = stage.inlet.clone("Second feed")
    assert list(stage.getInletStreams()) == [stage.inlet, stage.second]


def test_recompression_reactor_stream_ports():
    """Expose the inletstream and outletstream ports used by the CO2 train."""
    reactor = unitop()
    reactor.inletstream = None
    reactor.outletstream = None
    assert reactor.getInletStreams().isEmpty()
    assert reactor.getOutletStreams().isEmpty()
    for inlet in (_feed(), _feed().clone("replacement")):
        reactor.inletstream = inlet
        reactor.outletstream = inlet.clone("reactor outlet")
        assert list(reactor.getInletStreams()) == [inlet]
        assert list(reactor.getOutletStreams()) == [reactor.outletstream]


def _java_stream_list(*streams):
    result = JClass("java.util.ArrayList")()
    for stream in streams:
        result.add(stream)
    return result


class PythonSplitter(unitop):
    """Expose both persistent outlet objects from a wrapped Java splitter."""

    def __init__(self, inlet):
        super().__init__()
        self.setName("Python splitter")
        self.inlet = inlet
        self.splitter = jneqsim.process.equipment.splitter.Splitter("split", inlet)
        self.splitter.setSplitFactors([0.4, 0.6])
        self.outlets = [self.splitter.getSplitStream(i) for i in range(2)]

    @JOverride
    def getOutletStreams(self):
        return _java_stream_list(*self.outlets)

    @JOverride
    def run(self, cid=None):
        self.splitter.run(cid)


class PythonMixer(unitop):
    """Expose both feeds while keeping the base class's single-outlet convention."""

    def __init__(self, *inlets):
        super().__init__()
        self.setName("Python mixer")
        self.inlets = inlets
        self.mixer = jneqsim.process.equipment.mixer.Mixer("mix")
        for inlet in inlets:
            self.mixer.addStream(inlet)
        self.outlet = self.mixer.getOutletStream()

    @JOverride
    def getInletStreams(self):
        return _java_stream_list(*self.inlets)

    @JOverride
    def run(self, cid=None):
        self.mixer.run(cid)


def _branched_first_run(optimized, multiple_ports, reverse_insertion):
    feed = _feed()
    units = [feed]
    edges = []
    if multiple_ports:
        splitter = PythonSplitter(feed)
        units.append(splitter)
        branch_feeds = splitter.outlets
        upstream = splitter.getName()
        edges.append((feed.getName(), upstream))
    else:
        # Two independent calculations consume the same stream. This is not a split.
        branch_feeds = [feed, feed]
        upstream = feed.getName()
    stages = [
        PythonStage(inlet, f"Stage {index}") for index, inlet in enumerate(branch_feeds)
    ]
    units.extend(stages)
    edges.extend((upstream, stage.getName()) for stage in stages)
    if multiple_ports:
        mixer = PythonMixer(*(stage.outlet for stage in stages))
        units.append(mixer)
        products = [(mixer.getName(), mixer.outlet)]
        edges.extend((stage.getName(), mixer.getName()) for stage in stages)
    else:
        products = [(stage.getName(), stage.outlet) for stage in stages]
    coolers = []
    for index, (source_name, product) in enumerate(products):
        cooler = jneqsim.process.equipment.heatexchanger.Cooler(
            f"Cooler {index}", product
        )
        cooler.setOutTemperature(30.0, "C")
        units.append(cooler)
        coolers.append(cooler)
        edges.append((source_name, cooler.getName()))
    process = jneqsim.process.processmodel.ProcessSystem()
    process.setUseOptimizedExecution(optimized)
    for equipment in reversed(units) if reverse_insertion else units:
        process.add(equipment)
    process.run()
    if optimized:
        position = {
            unit.getName(): index
            for index, unit in enumerate(process.getTopologicalOrder())
        }
        # Only dependency order is specified; siblings may run in either order.
        assert set(position) == {unit.getName() for unit in units}
        for source, destination in edges:
            assert position[source] < position[destination]
    for cooler in coolers:
        assert cooler.getDuty() < 0.0
        assert cooler.getOutletStream().getFlowRate("kg/sec") == pytest.approx(
            feed.getFlowRate("kg/sec"), rel=1e-9
        )
    return [cooler.getDuty() for cooler in coolers]


@pytest.mark.parametrize("multiple_ports", [False, True], ids=["shared", "split-mix"])
@pytest.mark.parametrize("reverse_insertion", [False, True], ids=["forward", "reverse"])
def test_branched_first_run_matches_sequential(multiple_ports, reverse_insertion):
    expected = _branched_first_run(False, multiple_ports, False)
    actual = _branched_first_run(True, multiple_ports, reverse_insertion)
    assert actual == pytest.approx(expected, rel=1e-6)
