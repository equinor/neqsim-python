
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import jneqsim.fluidmechanics.flowsystem
from jneqsim import _p_d1b57bf05da3 as shipsystem
import jneqsim._p_d1b57bf05da3
from jneqsim import _p_89447e8966c1 as stirredcellsystem
import jneqsim._p_89447e8966c1
from jneqsim import _p_2eeb49e4baea as twophasepipeflowsystem
import jneqsim._p_2eeb49e4baea
from jneqsim import _p_89025cbb9709 as twophasereactorflowsystem
import jneqsim._p_89025cbb9709
import jneqsim.fluidmechanics.geometrydefinitions.pipe
import jneqsim.thermo.system
import typing



class TwoPhaseFlowSystem(jneqsim.fluidmechanics.flowsystem.FlowSystem):
    pipe: jneqsim.fluidmechanics.geometrydefinitions.pipe.PipeData = ...
    @typing.overload
    def __init__(self): ...
    @typing.overload
    def __init__(self, systemInterface: jneqsim.thermo.system.SystemInterface): ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.flowsystem.twophaseflowsystem")``.

    TwoPhaseFlowSystem: typing.Type[TwoPhaseFlowSystem]
    shipsystem: jneqsim._p_d1b57bf05da3.__module_protocol__
    stirredcellsystem: jneqsim._p_89447e8966c1.__module_protocol__
    twophasepipeflowsystem: jneqsim._p_2eeb49e4baea.__module_protocol__
    twophasereactorflowsystem: jneqsim._p_89025cbb9709.__module_protocol__

__all__ = ['TwoPhaseFlowSystem', '__module_protocol__', 'shipsystem', 'stirredcellsystem', 'twophasepipeflowsystem', 'twophasereactorflowsystem']
