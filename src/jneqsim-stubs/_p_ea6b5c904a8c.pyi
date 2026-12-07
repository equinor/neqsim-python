
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim._p_e12d47a600b4
from jneqsim import _p_f81794a057cc as onephasepipeflownodevisualization
import jneqsim._p_f81794a057cc
import typing



class OnePhaseFlowNodeVisualization(jneqsim._p_e12d47a600b4.FlowNodeVisualization):
    def __init__(self): ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.util.fluidmechanicsvisualization.flownodevisualization.onephaseflownodevisualization")``.

    OnePhaseFlowNodeVisualization: typing.Type[OnePhaseFlowNodeVisualization]
    onephasepipeflownodevisualization: jneqsim._p_f81794a057cc.__module_protocol__

__all__ = ['OnePhaseFlowNodeVisualization', '__module_protocol__', 'onephasepipeflownodevisualization']
