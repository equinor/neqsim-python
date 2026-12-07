
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim.fluidmechanics.flownode
import jneqsim._p_e12d47a600b4
import typing



class TwoPhaseFlowNodeVisualization(jneqsim._p_e12d47a600b4.FlowNodeVisualization):
    def __init__(self): ...
    def setData(self, flowNodeInterface: jneqsim.fluidmechanics.flownode.FlowNodeInterface) -> None: ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.util.fluidmechanicsvisualization.flownodevisualization.twophaseflownodevisualization")``.

    TwoPhaseFlowNodeVisualization: typing.Type[TwoPhaseFlowNodeVisualization]
