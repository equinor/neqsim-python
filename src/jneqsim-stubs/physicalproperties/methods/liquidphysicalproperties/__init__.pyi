
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim.physicalproperties.methods
from jneqsim import _p_f26fe6c97ebd as conductivity
import jneqsim._p_f26fe6c97ebd
from jneqsim import _p_eb876a633514 as density
import jneqsim._p_eb876a633514
from jneqsim import _p_b2e8f678f47d as diffusivity
import jneqsim._p_b2e8f678f47d
from jneqsim import _p_fc31f12fc0a1 as viscosity
import jneqsim._p_fc31f12fc0a1
import jneqsim.physicalproperties.methods.methodinterface
import jneqsim.physicalproperties.system
import typing



class LiquidPhysicalPropertyMethod(jneqsim.physicalproperties.methods.PhysicalPropertyMethod):
    def __init__(self, physicalProperties: jneqsim.physicalproperties.system.PhysicalProperties): ...
    def setPhase(self, physicalProperties: jneqsim.physicalproperties.system.PhysicalProperties) -> None: ...

class ReferenceWaterTransportProperties(LiquidPhysicalPropertyMethod, jneqsim.physicalproperties.methods.methodinterface.DensityInterface, jneqsim.physicalproperties.methods.methodinterface.ViscosityInterface, jneqsim.physicalproperties.methods.methodinterface.ConductivityInterface):
    def __init__(self, physicalProperties: jneqsim.physicalproperties.system.PhysicalProperties): ...
    def calcConductivity(self) -> float: ...
    def calcDensity(self) -> float: ...
    def calcViscosity(self) -> float: ...
    def clone(self) -> 'ReferenceWaterTransportProperties': ...
    def getPureComponentViscosity(self, int: int) -> float: ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.physicalproperties.methods.liquidphysicalproperties")``.

    LiquidPhysicalPropertyMethod: typing.Type[LiquidPhysicalPropertyMethod]
    ReferenceWaterTransportProperties: typing.Type[ReferenceWaterTransportProperties]
    conductivity: jneqsim._p_f26fe6c97ebd.__module_protocol__
    density: jneqsim._p_eb876a633514.__module_protocol__
    diffusivity: jneqsim._p_b2e8f678f47d.__module_protocol__
    viscosity: jneqsim._p_fc31f12fc0a1.__module_protocol__

__all__ = ['LiquidPhysicalPropertyMethod', 'ReferenceWaterTransportProperties', '__module_protocol__', 'conductivity', 'density', 'diffusivity', 'viscosity']
