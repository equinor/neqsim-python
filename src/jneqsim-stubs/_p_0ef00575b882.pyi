
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

from jneqsim import _p_fbd90f48b453 as fluidboundarynonreactivenode
import jneqsim._p_fbd90f48b453
from jneqsim import _p_545b0401fec7 as fluidboundaryreactivenode
import jneqsim._p_545b0401fec7
import jneqsim.thermo.system
import typing



class FluidBoundaryNodeInterface:
    def getBulkSystem(self) -> jneqsim.thermo.system.SystemInterface: ...

class FluidBoundaryNode(FluidBoundaryNodeInterface):
    @typing.overload
    def __init__(self): ...
    @typing.overload
    def __init__(self, systemInterface: jneqsim.thermo.system.SystemInterface): ...
    def getBulkSystem(self) -> jneqsim.thermo.system.SystemInterface: ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.flownode.fluidboundary.heatmasstransfercalc.finitevolumeboundary.fluidboundarynode")``.

    FluidBoundaryNode: typing.Type[FluidBoundaryNode]
    FluidBoundaryNodeInterface: typing.Type[FluidBoundaryNodeInterface]
    fluidboundarynonreactivenode: jneqsim._p_fbd90f48b453.__module_protocol__
    fluidboundaryreactivenode: jneqsim._p_545b0401fec7.__module_protocol__

__all__ = ['FluidBoundaryNode', 'FluidBoundaryNodeInterface', '__module_protocol__', 'fluidboundarynonreactivenode', 'fluidboundaryreactivenode']
