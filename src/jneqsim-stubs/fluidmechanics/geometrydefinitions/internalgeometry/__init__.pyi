
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

from jneqsim import _p_14db4ed0c225 as packings
import jneqsim._p_14db4ed0c225
from jneqsim import _p_ed7e3d3b03ee as wall
import jneqsim._p_ed7e3d3b03ee
import typing


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.geometrydefinitions.internalgeometry")``.

    packings: jneqsim._p_14db4ed0c225.__module_protocol__
    wall: jneqsim._p_ed7e3d3b03ee.__module_protocol__

__all__ = ['__module_protocol__', 'packings', 'wall']
