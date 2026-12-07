
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import java.io
import java.lang
from jneqsim import _p_e3bbd55de476 as commonphasephysicalproperties
import jneqsim._p_e3bbd55de476
from jneqsim.physicalproperties.methods import gasphysicalproperties as gasphysicalproperties
import jneqsim.physicalproperties.methods.gasphysicalproperties
from jneqsim.physicalproperties.methods import liquidphysicalproperties as liquidphysicalproperties
import jneqsim.physicalproperties.methods.liquidphysicalproperties
import jneqsim.physicalproperties.methods.methodinterface
from jneqsim.physicalproperties.methods import solidphysicalproperties as solidphysicalproperties
import jneqsim.physicalproperties.methods.solidphysicalproperties
import jneqsim.physicalproperties.system
import typing



class PhysicalPropertyMethodInterface(java.lang.Cloneable, java.io.Serializable):
    def clone(self) -> 'PhysicalPropertyMethodInterface': ...
    def setPhase(self, physicalProperties: jneqsim.physicalproperties.system.PhysicalProperties) -> None: ...
    def tuneModel(self, double: float, double2: float, double3: float) -> None: ...

class PhysicalPropertyMethod(PhysicalPropertyMethodInterface):
    def __init__(self, physicalProperties: jneqsim.physicalproperties.system.PhysicalProperties): ...
    def clone(self) -> 'PhysicalPropertyMethod': ...
    def equals(self, object: typing.Any) -> bool: ...
    def getClass(self) -> typing.Type[typing.Any]: ...
    def hashCode(self) -> int: ...
    def notify(self) -> None: ...
    def notifyAll(self) -> None: ...
    def setPhase(self, physicalProperties: jneqsim.physicalproperties.system.PhysicalProperties) -> None: ...
    def toString(self) -> java.lang.String: ...
    def tuneModel(self, double: float, double2: float, double3: float) -> None: ...
    @typing.overload
    def wait(self) -> None: ...
    @typing.overload
    def wait(self, long: int) -> None: ...
    @typing.overload
    def wait(self, long: int, int: int) -> None: ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.physicalproperties.methods")``.

    PhysicalPropertyMethod: typing.Type[PhysicalPropertyMethod]
    PhysicalPropertyMethodInterface: typing.Type[PhysicalPropertyMethodInterface]
    commonphasephysicalproperties: jneqsim._p_e3bbd55de476.__module_protocol__
    gasphysicalproperties: jneqsim.physicalproperties.methods.gasphysicalproperties.__module_protocol__
    liquidphysicalproperties: jneqsim.physicalproperties.methods.liquidphysicalproperties.__module_protocol__
    methodinterface: jneqsim.physicalproperties.methods.methodinterface.__module_protocol__
    solidphysicalproperties: jneqsim.physicalproperties.methods.solidphysicalproperties.__module_protocol__

__all__ = ['PhysicalPropertyMethod', 'PhysicalPropertyMethodInterface', '__module_protocol__', 'commonphasephysicalproperties', 'gasphysicalproperties', 'liquidphysicalproperties', 'methodinterface', 'solidphysicalproperties']
