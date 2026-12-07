
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

from jneqsim import _p_d366edb3a045 as stirredcellsolver
import jneqsim._p_d366edb3a045
from jneqsim import _p_22a38c99032c as twophasepipeflowsolver
import jneqsim._p_22a38c99032c
import typing


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.flowsolver.twophaseflowsolver")``.

    stirredcellsolver: jneqsim._p_d366edb3a045.__module_protocol__
    twophasepipeflowsolver: jneqsim._p_22a38c99032c.__module_protocol__

__all__ = ['__module_protocol__', 'stirredcellsolver', 'twophasepipeflowsolver']
