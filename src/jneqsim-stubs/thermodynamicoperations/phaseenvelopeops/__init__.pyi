
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

from jneqsim import _p_940f2e11bc51 as multicomponentenvelopeops
import jneqsim._p_940f2e11bc51
from jneqsim import _p_b5f8ee21bf3e as reactivecurves
import jneqsim._p_b5f8ee21bf3e
import typing


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.thermodynamicoperations.phaseenvelopeops")``.

    multicomponentenvelopeops: jneqsim._p_940f2e11bc51.__module_protocol__
    reactivecurves: jneqsim._p_b5f8ee21bf3e.__module_protocol__

__all__ = ['__module_protocol__', 'multicomponentenvelopeops', 'reactivecurves']
