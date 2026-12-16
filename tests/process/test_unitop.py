from neqsim.process.unitop import unitop
from neqsim.thermo import fluid
from neqsim import jneqsim
from jpype import JOverride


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

    def __init__(self, inlet):
        super().__init__()
        self.setName("Python stage")
        self.inlet = inlet
        self.outlet = inlet.clone("Stage outlet")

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
