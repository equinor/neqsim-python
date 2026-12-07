
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim._p_4bf3f62f9e44
from jneqsim import _p_9832df58d183 as pipeflowvisualization
import jneqsim._p_9832df58d183
import typing



class OnePhaseFlowVisualization(jneqsim._p_4bf3f62f9e44.FlowSystemVisualization):
    @typing.overload
    def __init__(self): ...
    @typing.overload
    def __init__(self, int: int, int2: int): ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.util.fluidmechanicsvisualization.flowsystemvisualization.onephaseflowvisualization")``.

    OnePhaseFlowVisualization: typing.Type[OnePhaseFlowVisualization]
    pipeflowvisualization: jneqsim._p_9832df58d183.__module_protocol__

__all__ = ['OnePhaseFlowVisualization', '__module_protocol__', 'pipeflowvisualization']
