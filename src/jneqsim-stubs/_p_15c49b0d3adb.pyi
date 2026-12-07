
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim.fluidmechanics.flownode
import jneqsim._p_5df25bf0dc2d
from jneqsim import _p_e14a45ca95f8 as interphasepipeflow
import jneqsim._p_e14a45ca95f8
from jneqsim import _p_5f2dc8ff7bc8 as interphasereactorflow
import jneqsim._p_5f2dc8ff7bc8
from jneqsim import _p_e58201959bd8 as stirredcell
import jneqsim._p_e58201959bd8
import typing



class InterphaseTwoPhase(jneqsim._p_5df25bf0dc2d.InterphaseTransportCoefficientBaseClass):
    @typing.overload
    def __init__(self): ...
    @typing.overload
    def __init__(self, flowNodeInterface: jneqsim.fluidmechanics.flownode.FlowNodeInterface): ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.flownode.fluidboundary.interphasetransportcoefficient.interphasetwophase")``.

    InterphaseTwoPhase: typing.Type[InterphaseTwoPhase]
    interphasepipeflow: jneqsim._p_e14a45ca95f8.__module_protocol__
    interphasereactorflow: jneqsim._p_5f2dc8ff7bc8.__module_protocol__
    stirredcell: jneqsim._p_e58201959bd8.__module_protocol__

__all__ = ['InterphaseTwoPhase', '__module_protocol__', 'interphasepipeflow', 'interphasereactorflow', 'stirredcell']
