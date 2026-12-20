<h1>
  <img src="https://github.com/equinor/neqsim/blob/master/docs/wiki/neqsimlogocircleflatsmall.png" alt="NeqSim Logo" width="120" valign="middle">&nbsp;NeqSim Python
</h1>

<p align="center">
  <strong>Python interface to the NeqSim engine — fluid properties, process simulation, and PVT analysis from Python and Jupyter notebooks.</strong>
</p>

<p align="center">
  <a href="https://github.com/equinor/neqsim-python/actions/workflows/runtests.yml?query=branch%3Amaster"><img src="https://github.com/equinor/neqsim-python/actions/workflows/runtests.yml/badge.svg?branch=master" alt="Tests"></a>
  <a href="https://github.com/equinor/neqsim-python/actions/workflows/publish-to-test-pypi.yml"><img src="https://github.com/equinor/neqsim-python/actions/workflows/publish-to-test-pypi.yml/badge.svg?branch=master" alt="Publish"></a>
  <a href="https://pypi.org/project/neqsim/"><img src="https://img.shields.io/pypi/v/neqsim.svg?label=PyPI" alt="PyPI"></a>
  <a href="https://pypi.org/project/neqsim/"><img src="https://img.shields.io/pypi/pyversions/neqsim.svg" alt="Python"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue.svg" alt="License"></a>
</p>

<p align="center">
  <a href="#-quick-start">Quick Start</a> ·
  <a href="#-process-simulation">Process Simulation</a> ·
  <a href="#-pvt-simulation">PVT Simulation</a> ·
  <a href="#-examples">Examples</a> ·
  <a href="https://equinor.github.io/neqsimhome/">Docs</a> ·
  <a href="https://github.com/equinor/neqsim/discussions">Community</a>
</p>

---

## What is NeqSim Python?

NeqSim Python is part of the [NeqSim project](https://equinor.github.io/neqsimhome/) — a Python interface to the [NeqSim Java library](https://github.com/equinor/neqsim) for estimation of fluid behavior and process design for oil and gas production. For an introduction see [Introduction to Process Modelling with NeqSim in Python](https://equinor.github.io/neqsimhome/doc/neqsim-python/book_single.html).

It provides Python toolboxes such as [thermoTools](https://github.com/equinor/neqsim-python/blob/master/src/neqsim/thermo/thermoTools.py) and [processTools](https://github.com/equinor/neqsim-python/blob/master/src/neqsim/process/processTools.py) that streamline the use of NeqSim, plus direct access to the full Java API via the `jneqsim` gateway.

| Capability | What you get |
|------------|-------------|
| **Thermodynamics** | 60+ EOS models (SRK, PR, CPA, GERG-2008, …), flash calculations, phase envelopes |
| **Physical properties** | Density, viscosity, thermal conductivity, surface tension |
| **Process simulation** | 33+ equipment types — separators, compressors, heat exchangers, valves, pumps, reactors |
| **PVT simulation** | CME, CVD, differential liberation, separator tests, swelling, viscosity |
| **Pipeline & flow** | Steady-state multiphase pipe flow (Beggs & Brill), pipe networks |

---

## 🚀 Quick Start

### Install

<table>
<tr><td><strong>pip</strong> (requires Java 17+)</td><td><strong>conda</strong> (Java included)</td></tr>
<tr>
<td>

```bash
pip install neqsim
```

</td>
<td>

```bash
conda install -c conda-forge neqsim
```

</td>
</tr>
</table>

> **Prerequisites:** Python 3.11+ and Java 17+ (NeqSim 3.15+ requires Java 17 or higher; earlier NeqSim releases required Java 11+). The conda package automatically installs OpenJDK — no separate Java setup needed. For pip, install Java from [Adoptium](https://adoptium.net/).

#### Windows paths and Java type stubs

Bundled Java stub paths are limited to 80 characters relative to `site-packages`
to leave room for Windows installation directories under the legacy 260-character
path limit. Exceptionally long installation prefixes can still exceed that limit;
use a shorter virtual-environment path in that case.

The longest Java package paths are stored in short internal stub modules and
reexported under their original names. IDE completion and typing for chained
access such as `jneqsim.fluidmechanics.flownode.fluidboundary` are preserved.
Common direct typing imports such as `from jneqsim.thermo.system import SystemInterface`
also retain their normal paths. Direct typing imports from relocated deep packages
are not supported; use chained access from `from neqsim import jneqsim` instead.
Runtime Java names and JPype access are unchanged. Regenerating stubs with
`uv run python scripts/generate_stubs.py` applies the same compaction automatically.

### Try it now

```python
from neqsim.thermo import fluid, TPflash, printFrame

# Create a natural gas fluid
fl = fluid('srk')
fl.addComponent('methane', 0.85)
fl.addComponent('ethane', 0.10)
fl.addComponent('propane', 0.05)
fl.setTemperature(25.0, 'C')
fl.setPressure(60.0, 'bara')
fl.setMixingRule('classic')

TPflash(fl)
printFrame(fl)

print(f"Gas density:    {fl.getPhase('gas').getDensity('kg/m3'):.2f} kg/m3")
print(f"Gas viscosity:  {fl.getPhase('gas').getViscosity('kg/msec'):.6f} kg/(m*s)")
print(f"Z-factor:       {fl.getPhase('gas').getZ():.4f}")
```

---

## 🔧 Process Simulation

NeqSim Python provides multiple ways to build process simulations:

<details>
<summary><strong>1. Python Wrappers</strong> — recommended for beginners & notebooks</summary>

Simple functions with a global process — great for prototyping:

```python
from neqsim.thermo import fluid
from neqsim.process import stream, compressor, separator, runProcess, clearProcess

clearProcess()
feed = fluid('srk')
feed.addComponent('methane', 0.9)
feed.addComponent('ethane', 0.1)
feed.setTemperature(30.0, 'C')
feed.setPressure(50.0, 'bara')
feed.setTotalFlowRate(10.0, 'MSm3/day')

inlet = stream('inlet', feed)
sep = separator('separator', inlet)
comp = compressor('compressor', sep.getGasOutStream(), pres=100.0)
runProcess()

print(f"Compressor power: {comp.getPower()/1e6:.2f} MW")
```

</details>

<details>
<summary><strong>2. ProcessContext</strong> — recommended for production code</summary>

Context manager with explicit process control — supports multiple independent processes:

```python
from neqsim.thermo import fluid
from neqsim.process import ProcessContext

feed = fluid('srk')
feed.addComponent('methane', 0.9)
feed.addComponent('ethane', 0.1)
feed.setTemperature(30.0, 'C')
feed.setPressure(50.0, 'bara')

with ProcessContext("Compression Train") as ctx:
    inlet = ctx.stream('inlet', feed)
    sep = ctx.separator('separator', inlet)
    comp = ctx.compressor('compressor', sep.getGasOutStream(), pres=100.0)
    ctx.run()
    print(f"Compressor power: {comp.getPower()/1e6:.2f} MW")
```

</details>

<details>
<summary><strong>3. ProcessBuilder</strong> — fluent API for configuration-driven design</summary>

Chainable builder pattern:

```python
from neqsim.thermo import fluid
from neqsim.process import ProcessBuilder

feed = fluid('srk')
feed.addComponent('methane', 0.9)
feed.addComponent('ethane', 0.1)
feed.setTemperature(30.0, 'C')
feed.setPressure(50.0, 'bara')

process = (ProcessBuilder("Compression Train")
    .add_stream('inlet', feed)
    .add_separator('separator', 'inlet')
    .add_compressor('compressor', 'separator', pressure=100.0)
    .run())

print(f"Compressor power: {process.get('compressor').getPower()/1e6:.2f} MW")
```

</details>

<details>
<summary><strong>4. Direct Java Access</strong> — full control via jneqsim</summary>

Explicit process management using the Java API — for advanced features see the [NeqSim Java repo](https://github.com/equinor/neqsim):

```python
from neqsim import jneqsim
from neqsim.thermo import fluid

feed = fluid('srk')
feed.addComponent('methane', 0.9)
feed.addComponent('ethane', 0.1)
feed.setTemperature(30.0, 'C')
feed.setPressure(50.0, 'bara')

# Create equipment using Java classes
inlet = jneqsim.process.equipment.stream.Stream('inlet', feed)
sep = jneqsim.process.equipment.separator.Separator('separator', inlet)
comp = jneqsim.process.equipment.compressor.Compressor('compressor', sep.getGasOutStream())
comp.setOutletPressure(100.0)

# Create and run process explicitly
process = jneqsim.process.processmodel.ProcessSystem()
process.add(inlet)
process.add(sep)
process.add(comp)
process.run()

print(f"Compressor power: {comp.getPower()/1e6:.2f} MW")
```

</details>

### Connecting a Python unit operation

For a single material inlet and outlet, assign the live NeqSim stream objects to
`self.inlet` and `self.outlet` before adding the unit to the process. The
`neqsim.process.unitop.unitop` base class also recognizes `self.inputstream`
and `self.outputstream`, followed by `self.inletstream` and `self.outletstream`
as fallbacks. The process graph can then schedule the
Python unit between its feed and its downstream equipment on the first run.

Keep the outlet object connected to downstream equipment and update its fluid
in `run`. For multiple ports or other attribute names, override
`getInletStreams()` and `getOutletStreams()` with `@JOverride` and return
Java lists containing the actual connected streams. See the
[process graph tests](tests/process/test_unitop.py), including shared feeds and
a Python splitter and mixer with multiple ports. Independent branches need not
have a fixed order; every upstream dependency must precede its consumer.

### Selecting the hydrate equilibrium boundary

`neqsim.thermo.hydt(fluid)` uses the Java engine's automatic hydrate structure
selection and returns the controlling onset temperature in **kelvin**. The call
updates the supplied fluid and enables hydrate checking. Use fresh clones when
comparing calculations at the same inlet state:

```python
from neqsim.thermo import fluid, hydt

wet_gas = fluid("cpa")
wet_gas.addComponent("methane", 95.0)
wet_gas.addComponent("propane", 5.0)
wet_gas.addComponent("water", 10.0)
wet_gas.setMixingRule(10)
wet_gas.setPressure(50.0, "bara")
wet_gas.setTemperature(280.0, "K")

automatic_kelvin = hydt(wet_gas.clone())
structure_i_kelvin = hydt(wet_gas.clone(), type=1)
structure_ii_kelvin = hydt(wet_gas.clone(), type=2)
```

The explicit positional and keyword selectors remain supported. Earlier Python
versions defaulted to structure I; use `type=1` to preserve that behavior. For
propane-containing natural gas, structure II can give a materially higher onset.
See the executable [hydrate example](examples/hydrateEquilibrium.py) and
[unreleased compatibility notes](docs/release-notes/unreleased.md). These are
equilibrium calculations, not predictions of formation time or measured-model
validation.

### Choosing an Approach

| Use Case | Recommended Approach |
|----------|---------------------|
| Learning & prototyping | Python wrappers |
| Jupyter notebooks | Python wrappers |
| Production applications | ProcessContext |
| Multiple parallel processes | ProcessContext |
| Configuration-driven design | ProcessBuilder |
| Advanced Java features | Direct Java access |

> **The `jneqsim` gateway is the first-class path for the long tail.** Only a
> curated subset of NeqSim's ~2500 Java classes has hand-written Python
> wrappers. Mechanical design, safety, field development, automation, and most
> specialized equipment are used directly through `jneqsim` — no wrapper needed.

---

## 🔎 Discovering the Full API

Direct `jneqsim` access is powerful but hard to explore (a `JPackage` has no
autocomplete). The `neqsim.discovery` module scans the API at runtime so you can
list, search, and inspect every class from Python:

```python
from neqsim import discovery

discovery.list_equipment()                 # every process-equipment class
discovery.list_packages('process')         # sub-packages of neqsim.process
discovery.find_classes('scrubber')         # search the whole API by keyword
print(discovery.describe('Compressor'))    # constructors + methods via reflection

Compressor = discovery.get_class('Compressor')   # JClass by simple or full name
```

For IDE autocomplete and type checking across the entire Java API, generate type
stubs (already packaged as `jneqsim-stubs`, regenerate with
`python scripts/generate_stubs.py`) and point your editor at `src`. An offline
API manifest (`python scripts/generate_api_manifest.py`) lets `discovery` list,
search, and describe classes instantly and JVM-free.

Use `equipment_api.method_docs` to look up a method without reflection. It returns
one dictionary per public overload, including inherited NeqSim methods:

```python
from neqsim import equipment_api

rate, = equipment_api.method_docs("GasTurbinePerformanceMap", "getHeatRate")
print([(p["name"], p["unit"]) for p in rate["parameters"]])
# [('isoHeatRateKJPerKWh', 'kJ/kWh'), ('loadFraction', '1'), ('ambientTemperatureK', 'K')]
print(rate["returns"]["unit"])  # kJ/kWh
```

The first argument is ISO heat rate, **not rated power**. `1` is dimensionless.
Units are extracted from Javadoc; `None` means unknown, variable or not applicable.
Read the descriptions for conditions and limits. The index describes the bundled
engine, not a custom classpath, and does not enforce ranges or change JPype `help()`.

For direct access without importing Python or starting Java, open the wheel's
`neqsim/data/equipment_api.json.gz` as gzip JSON. `classes` maps qualified
names under `neqsim.process.equipment.{compressor,powergeneration,util}` to
zero-based indices into `methods`. Each method has a `declaring_class`, `name`,
`summary`, ordered `parameters` and `returns`. To regenerate with a JDK and
JPype, run `python scripts/generate_equipment_api.py PATH_TO_NEQSIM_CLONE`;
the generator reads the `v<project.version>` Git tag, not the working tree.

### Typed, validated flowsheets (optional)

With `pip install "neqsim[schema]"` you can build flowsheets from typed
[pydantic](https://docs.pydantic.dev) models — autocomplete and validation
*before* the JVM runs:

```python
from neqsim.process.schema import ProcessModel, Fluid, Unit

model = ProcessModel(
    fluid=Fluid(eos="srk", components={"methane": 0.9, "ethane": 0.1}),
    process=[
        Unit(type="Stream", name="feed",
             properties={"flowRate": [50000.0, "kg/hr"], "pressure": [50.0, "bara"]}),
        Unit(type="Separator", name="HP Sep", inlet="feed"),
    ],
)
result = model.run()           # validates, builds, and runs
```

### Component-name helpers

```python
from neqsim.thermo.components import find_components, suggest_component
find_components("glycol")            # search the component database
suggest_component("methan")          # ['methane', 'methanol', ...] — catch typos
```

### Rich Jupyter display

Streams and processes render as HTML tables in notebooks automatically (just
display the object) — no extra call needed.

### Results to pandas

One helper turns any process into a tidy stream table (works for every
equipment type, because it walks the flowsheet's streams):

```python
from neqsim.process import stream_table, equipment_table, runProcess

runProcess()
stream_table()        # one row per stream: flow, T, P, phases, density, molar mass
equipment_table()     # one row per unit: name, type, inlet/outlet counts

stream_table(my_process)   # or pass an explicit ProcessSystem / ProcessContext
```

---

## 🧪 PVT Simulation

NeqSim includes a `pvtsimulation` package for common PVT experiments (CCE/CME, CVD, differential liberation, separator tests, swelling, viscosity, etc.) and tuning workflows.

- [PVT simulation documentation](docs/pvt_simulation.md)
- [PVT examples with direct Java access](examples/pvtsimulation/README.md)

---

## 📂 Examples

Explore ready-to-run examples in the [examples folder](https://github.com/equinor/neqsim-python/tree/master/examples):

- Process simulation — [processApproaches.py](https://github.com/equinor/neqsim-python/blob/master/examples/processApproaches.py) (all four approaches)
- Flash calculations, phase envelopes, hydrate prediction
- Compressor trains, heat exchangers, separation processes
- Jupyter notebooks in [examples/jupyter/](https://github.com/equinor/neqsim-python/tree/master/examples/jupyter)
- [Google Colab examples](https://colab.research.google.com/github/EvenSol/NeqSim-Colab/blob/master/notebooks/examples_of_NeqSim_in_Colab.ipynb)

---

## ⚙️ Technical Notes

[JPype](https://github.com/jpype-project/jpype) bridges Python and Java. See the [JPype installation guide](https://jpype.readthedocs.io/en/latest/install.html) for platform-specific details. Ensure Python and Java are both 64-bit (or both 32-bit) — mixing architectures will crash on import.

The full list of Python dependencies is on the [dependencies page](https://github.com/equinor/neqsim-python/network/dependencies).

### JVM Startup Control

By default, `import neqsim` starts the JVM immediately. This can be tuned via environment variables:

| Variable | Default | Purpose |
|----------|---------|---------|
| `NEQSIM_JVM_AUTOSTART` | `1` | Set to `0`/`false`/`no` to disable automatic JVM startup on import. Call `init_jvm()` explicitly before using `jneqsim`. |
| `NEQSIM_JVM_ARGS` | *(none)* | Extra JVM startup arguments (space separated), appended after the default `-Xrs`. |
| `NEQSIM_JVM_MAX_HEAP` | *(none)* | Max JVM heap size, e.g. `2g` — passed as `-Xmx2g`. |

```python
import os
os.environ["NEQSIM_JVM_AUTOSTART"] = "0"  # must be set before `import neqsim`

from neqsim.neqsimpython import init_jvm, is_jvm_started

print(is_jvm_started())        # False
init_jvm(jvm_args=["-Xrs"])     # start explicitly, e.g. with custom args
print(is_jvm_started())        # True
```

`init_jvm()` is safe to call multiple times — it is a no-op if the JVM is already running.

---

## 🏗️ Contributing

We welcome contributions — bug fixes, new examples, documentation improvements, and more.

- [CONTRIBUTING.md](CONTRIBUTING.md) — Code of conduct and PR process
- [NeqSim Python Wiki](https://github.com/equinor/neqsim-python/wiki) — Guides and usage patterns

---

## 📚 Documentation & Resources

| Resource | Link |
|----------|------|
| **NeqSim homepage** | [equinor.github.io/neqsimhome](https://equinor.github.io/neqsimhome/) |
| **Python wiki** | [neqsim-python/wiki](https://github.com/equinor/neqsim-python/wiki) |
| **JavaDoc API** | [JavaDoc](https://equinor.github.io/neqsimhome/javadoc/site/apidocs/index.html) |
| **Discussion forum** | [GitHub Discussions](https://github.com/equinor/neqsim/discussions) |
| **NeqSim Java** | [equinor/neqsim](https://github.com/equinor/neqsim) |
| **MATLAB binding** | [equinor/neqsimmatlab](https://github.com/equinor/neqsimmatlab) |
| **Releases** | [GitHub Releases](https://github.com/equinor/neqsim-python/releases) |

---

## Versioning

NeqSim uses [SemVer](https://semver.org/) for versioning.

## Authors

Even Solbraa (esolbraa@gmail.com), Marlene Louise Lund

NeqSim development was initiated at [NTNU](https://www.ntnu.edu/employees/even.solbraa). A number of master and PhD students have contributed — we greatly acknowledge their contributions.

## License

[Apache-2.0](LICENSE)
