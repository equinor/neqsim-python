# Unreleased Python bridge corrections

These Python-only changes retain the bundled NeqSim **3.32.0** engine and the
current package version. They do not publish a release or modify the Java solver.

## Python unit operation connections

The `neqsim.process.unitop.unitop` base class now exposes connected Java stream
objects to the process graph. It checks `inlet` / `outlet`, then
`inputstream` / `outputstream`, then `inletstream` / `outletstream`. Missing or
non-stream values leave the corresponding port undeclared. It resolves the
current attribute on each graph query, without cloning or caching the stream.

Assign the ports before adding the unit to a process. Keep the outlet object
connected to downstream equipment and replace its fluid in `run`; replacing the
outlet object disconnects existing consumers. Override `getInletStreams()` and
`getOutletStreams()` with `@JOverride` and return Java lists for multiple ports.
The graph orders each producer before its consumers, including independent
branches sharing an inlet and Python splitters and mixers with multiple ports.

See [the process regression examples](../../tests/process/test_unitop.py).
This integrates the work reviewed in
[EvenSol/neqsim-python#5](https://github.com/EvenSol/neqsim-python/pull/5), which
addresses [NeqSim-Colab#312](https://github.com/EvenSol/NeqSim-Colab/issues/312).
