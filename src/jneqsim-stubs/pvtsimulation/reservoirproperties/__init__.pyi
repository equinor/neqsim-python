
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import java.lang
import jneqsim.pvtsimulation.reservoirproperties.materialbalance
import jneqsim.pvtsimulation.reservoirproperties.relpermeability
import typing



class CompositionEstimation:
    def __init__(self, double: float, double2: float): ...
    def equals(self, object: typing.Any) -> bool: ...
    @typing.overload
    def estimateH2Sconcentration(self) -> float: ...
    @typing.overload
    def estimateH2Sconcentration(self, double: float) -> float: ...
    def getClass(self) -> typing.Type[typing.Any]: ...
    def hashCode(self) -> int: ...
    def notify(self) -> None: ...
    def notifyAll(self) -> None: ...
    def toString(self) -> java.lang.String: ...
    @typing.overload
    def wait(self) -> None: ...
    @typing.overload
    def wait(self, long: int) -> None: ...
    @typing.overload
    def wait(self, long: int, int: int) -> None: ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.pvtsimulation.reservoirproperties")``.

    CompositionEstimation: typing.Type[CompositionEstimation]
    materialbalance: jneqsim.pvtsimulation.reservoirproperties.materialbalance.__module_protocol__
    relpermeability: jneqsim.pvtsimulation.reservoirproperties.relpermeability.__module_protocol__
