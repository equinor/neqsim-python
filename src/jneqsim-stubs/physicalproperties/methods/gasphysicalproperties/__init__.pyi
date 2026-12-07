
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import java.lang
import jneqsim.physicalproperties.methods
from jneqsim import _p_74bfeed76c3c as conductivity
import jneqsim._p_74bfeed76c3c
from jneqsim import _p_0cdebab0bf74 as density
import jneqsim._p_0cdebab0bf74
from jneqsim import _p_51b00d7d8a4f as diffusivity
import jneqsim._p_51b00d7d8a4f
from jneqsim import _p_1c9582d8066f as viscosity
import jneqsim._p_1c9582d8066f
import jneqsim.physicalproperties.system
import typing



class GasPhysicalPropertyMethod(jneqsim.physicalproperties.methods.PhysicalPropertyMethod):
    binaryMolecularDiameter: typing.MutableSequence[typing.MutableSequence[float]] = ...
    binaryEnergyParameter: typing.MutableSequence[typing.MutableSequence[float]] = ...
    binaryMolecularMass: typing.MutableSequence[typing.MutableSequence[float]] = ...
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
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.physicalproperties.methods.gasphysicalproperties")``.

    GasPhysicalPropertyMethod: typing.Type[GasPhysicalPropertyMethod]
    conductivity: jneqsim._p_74bfeed76c3c.__module_protocol__
    density: jneqsim._p_0cdebab0bf74.__module_protocol__
    diffusivity: jneqsim._p_51b00d7d8a4f.__module_protocol__
    viscosity: jneqsim._p_1c9582d8066f.__module_protocol__

__all__ = ['GasPhysicalPropertyMethod', '__module_protocol__', 'conductivity', 'density', 'diffusivity', 'viscosity']
