
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

from jneqsim import _p_e12d47a600b4 as flownodevisualization
import jneqsim._p_e12d47a600b4
from jneqsim import _p_4bf3f62f9e44 as flowsystemvisualization
import jneqsim._p_4bf3f62f9e44
import typing


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.util.fluidmechanicsvisualization")``.

    flownodevisualization: jneqsim._p_e12d47a600b4.__module_protocol__
    flowsystemvisualization: jneqsim._p_4bf3f62f9e44.__module_protocol__

__all__ = ['__module_protocol__', 'flownodevisualization', 'flowsystemvisualization']
