
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim.fluidmechanics.flownode
import jneqsim._p_5df25bf0dc2d
from jneqsim import _p_564800476684 as interphasepipeflow
import jneqsim._p_564800476684
import typing



class InterphaseOnePhase(jneqsim._p_5df25bf0dc2d.InterphaseTransportCoefficientBaseClass):
    @typing.overload
    def __init__(self): ...
    @typing.overload
    def __init__(self, flowNodeInterface: jneqsim.fluidmechanics.flownode.FlowNodeInterface): ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.flownode.fluidboundary.interphasetransportcoefficient.interphaseonephase")``.

    InterphaseOnePhase: typing.Type[InterphaseOnePhase]
    interphasepipeflow: jneqsim._p_564800476684.__module_protocol__

__all__ = ['InterphaseOnePhase', '__module_protocol__', 'interphasepipeflow']
