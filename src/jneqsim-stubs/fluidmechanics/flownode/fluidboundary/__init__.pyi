
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

from jneqsim import _p_2bd32cc6c344 as heatmasstransfercalc
import jneqsim._p_2bd32cc6c344
from jneqsim import _p_5df25bf0dc2d as interphasetransportcoefficient
import jneqsim._p_5df25bf0dc2d
import typing


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics.flownode.fluidboundary")``.

    heatmasstransfercalc: jneqsim._p_2bd32cc6c344.__module_protocol__
    interphasetransportcoefficient: jneqsim._p_5df25bf0dc2d.__module_protocol__

__all__ = ['__module_protocol__', 'heatmasstransfercalc', 'interphasetransportcoefficient']
