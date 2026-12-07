
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim.physicalproperties.methods
from jneqsim import _p_992b91938251 as conductivity
import jneqsim._p_992b91938251
from jneqsim import _p_a36b8fa4f67b as density
import jneqsim._p_a36b8fa4f67b
from jneqsim import _p_59f68fe5e492 as diffusivity
import jneqsim._p_59f68fe5e492
from jneqsim import _p_cf1041597afc as viscosity
import jneqsim._p_cf1041597afc
import jneqsim.physicalproperties.system
import typing



class SolidPhysicalPropertyMethod(jneqsim.physicalproperties.methods.PhysicalPropertyMethod):
    def __init__(self, physicalProperties: jneqsim.physicalproperties.system.PhysicalProperties): ...
    def setPhase(self, physicalProperties: jneqsim.physicalproperties.system.PhysicalProperties) -> None: ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.physicalproperties.methods.solidphysicalproperties")``.

    SolidPhysicalPropertyMethod: typing.Type[SolidPhysicalPropertyMethod]
    conductivity: jneqsim._p_992b91938251.__module_protocol__
    density: jneqsim._p_a36b8fa4f67b.__module_protocol__
    diffusivity: jneqsim._p_59f68fe5e492.__module_protocol__
    viscosity: jneqsim._p_cf1041597afc.__module_protocol__

__all__ = ['SolidPhysicalPropertyMethod', '__module_protocol__', 'conductivity', 'density', 'diffusivity', 'viscosity']
