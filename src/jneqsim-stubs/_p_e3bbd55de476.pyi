
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import java.lang
import jneqsim.physicalproperties.methods
from jneqsim import _p_ead2d79f8064 as conductivity
import jneqsim._p_ead2d79f8064
from jneqsim import _p_70865b21eefe as diffusivity
import jneqsim._p_70865b21eefe
from jneqsim import _p_294391651b82 as viscosity
import jneqsim._p_294391651b82
import jneqsim.physicalproperties.system
import typing



class CommonPhysicalPropertyMethod(jneqsim.physicalproperties.methods.PhysicalPropertyMethod):
    def __init__(self, physicalProperties: jneqsim.physicalproperties.system.PhysicalProperties): ...
    def clone(self) -> jneqsim.physicalproperties.methods.PhysicalPropertyMethod: ...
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
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.physicalproperties.methods.commonphasephysicalproperties")``.

    CommonPhysicalPropertyMethod: typing.Type[CommonPhysicalPropertyMethod]
    conductivity: jneqsim._p_ead2d79f8064.__module_protocol__
    diffusivity: jneqsim._p_70865b21eefe.__module_protocol__
    viscosity: jneqsim._p_294391651b82.__module_protocol__

__all__ = ['CommonPhysicalPropertyMethod', '__module_protocol__', 'conductivity', 'diffusivity', 'viscosity']
