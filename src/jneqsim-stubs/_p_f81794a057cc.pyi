
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim.fluidmechanics.flownode
import jneqsim._p_ea6b5c904a8c
import typing



class OnePhasePipeFlowNodeVisualization(jneqsim._p_ea6b5c904a8c.OnePhaseFlowNodeVisualization):
    def __init__(self): ...
    def setData(self, flowNodeInterface: jneqsim.fluidmechanics.flownode.FlowNodeInterface) -> None: ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.util.fluidmechanicsvisualization.flownodevisualization.onephaseflownodevisualization.onephasepipeflownodevisualization")``.

    OnePhasePipeFlowNodeVisualization: typing.Type[OnePhasePipeFlowNodeVisualization]
