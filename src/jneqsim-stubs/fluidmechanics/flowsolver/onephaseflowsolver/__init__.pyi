
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim.fluidmechanics.flowsolver
from jneqsim import _p_159905d1f6b3 as onephasepipeflowsolver
import jneqsim._p_159905d1f6b3
import typing



class OnePhaseFlowSolver(jneqsim.fluidmechanics.flowsolver.FlowSolver):
    def __init__(self): ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.flowsolver.onephaseflowsolver")``.

    OnePhaseFlowSolver: typing.Type[OnePhaseFlowSolver]
    onephasepipeflowsolver: jneqsim._p_159905d1f6b3.__module_protocol__

__all__ = ['OnePhaseFlowSolver', '__module_protocol__', 'onephasepipeflowsolver']
