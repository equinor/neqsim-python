
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import java.lang
import jneqsim.fluidmechanics.flowsystem
from jneqsim import _p_3364d81a420a as onephaseflowvisualization
import jneqsim._p_3364d81a420a
from jneqsim import _p_17f9635cb826 as twophaseflowvisualization
import jneqsim._p_17f9635cb826
import typing



class FlowSystemVisualizationInterface:
    def displayResult(self, string: typing.Union[java.lang.String, str]) -> None: ...
    @typing.overload
    def setNextData(self, flowSystemInterface: jneqsim.fluidmechanics.flowsystem.FlowSystemInterface) -> None: ...
    @typing.overload
    def setNextData(self, flowSystemInterface: jneqsim.fluidmechanics.flowsystem.FlowSystemInterface, double: float) -> None: ...
    def setPoints(self) -> None: ...

class FlowSystemVisualization(FlowSystemVisualizationInterface):
    @typing.overload
    def __init__(self): ...
    @typing.overload
    def __init__(self, int: int, int2: int): ...
    def displayResult(self, string: typing.Union[java.lang.String, str]) -> None: ...
    @typing.overload
    def setNextData(self, flowSystemInterface: jneqsim.fluidmechanics.flowsystem.FlowSystemInterface) -> None: ...
    @typing.overload
    def setNextData(self, flowSystemInterface: jneqsim.fluidmechanics.flowsystem.FlowSystemInterface, double: float) -> None: ...
    def setPoints(self) -> None: ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.util.fluidmechanicsvisualization.flowsystemvisualization")``.

    FlowSystemVisualization: typing.Type[FlowSystemVisualization]
    FlowSystemVisualizationInterface: typing.Type[FlowSystemVisualizationInterface]
    onephaseflowvisualization: jneqsim._p_3364d81a420a.__module_protocol__
    twophaseflowvisualization: jneqsim._p_17f9635cb826.__module_protocol__

__all__ = ['FlowSystemVisualization', 'FlowSystemVisualizationInterface', '__module_protocol__', 'onephaseflowvisualization', 'twophaseflowvisualization']
