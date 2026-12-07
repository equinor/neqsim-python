
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

from jneqsim import _p_0ef00575b882 as fluidboundarynode
import jneqsim._p_0ef00575b882
from jneqsim import _p_0239431b3383 as fluidboundarysolver
import jneqsim._p_0239431b3383
from jneqsim import _p_deb8c4115d37 as fluidboundarysystem
import jneqsim._p_deb8c4115d37
import typing


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.flownode.fluidboundary.heatmasstransfercalc.finitevolumeboundary")``.

    fluidboundarynode: jneqsim._p_0ef00575b882.__module_protocol__
    fluidboundarysolver: jneqsim._p_0239431b3383.__module_protocol__
    fluidboundarysystem: jneqsim._p_deb8c4115d37.__module_protocol__

__all__ = ['__module_protocol__', 'fluidboundarynode', 'fluidboundarysolver', 'fluidboundarysystem']
