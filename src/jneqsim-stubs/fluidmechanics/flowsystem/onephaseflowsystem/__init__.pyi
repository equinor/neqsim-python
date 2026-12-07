
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim.fluidmechanics.flowsystem
from jneqsim import _p_d1553aed2ab7 as pipeflowsystem
import jneqsim._p_d1553aed2ab7
import jneqsim.fluidmechanics.geometrydefinitions.pipe
import jneqsim.thermo.system
import typing



class OnePhaseFlowSystem(jneqsim.fluidmechanics.flowsystem.FlowSystem):
    pipe: jneqsim.fluidmechanics.geometrydefinitions.pipe.PipeData = ...
    @typing.overload
    def __init__(self): ...
    @typing.overload
    def __init__(self, systemInterface: jneqsim.thermo.system.SystemInterface): ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.flowsystem.onephaseflowsystem")``.

    OnePhaseFlowSystem: typing.Type[OnePhaseFlowSystem]
    pipeflowsystem: jneqsim._p_d1553aed2ab7.__module_protocol__

__all__ = ['OnePhaseFlowSystem', '__module_protocol__', 'pipeflowsystem']
