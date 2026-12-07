
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim._p_4bf3f62f9e44
from jneqsim import _p_a9b0304ab977 as twophasepipeflowvisualization
import jneqsim._p_a9b0304ab977
import typing



class TwoPhaseFlowVisualization(jneqsim._p_4bf3f62f9e44.FlowSystemVisualization):
    @typing.overload
    def __init__(self): ...
    @typing.overload
    def __init__(self, int: int, int2: int): ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.util.fluidmechanicsvisualization.flowsystemvisualization.twophaseflowvisualization")``.

    TwoPhaseFlowVisualization: typing.Type[TwoPhaseFlowVisualization]
    twophasepipeflowvisualization: jneqsim._p_a9b0304ab977.__module_protocol__

__all__ = ['TwoPhaseFlowVisualization', '__module_protocol__', 'twophasepipeflowvisualization']
