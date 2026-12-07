
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

from jneqsim import _p_7c9203471964 as purecompinterfacetension
import jneqsim._p_7c9203471964
from jneqsim import _p_9ea0912a8f0a as purecompviscosity
import jneqsim._p_9ea0912a8f0a
import typing


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.physicalproperties.util.parameterfitting.purecomponentparameterfitting")``.

    purecompinterfacetension: jneqsim._p_7c9203471964.__module_protocol__
    purecompviscosity: jneqsim._p_9ea0912a8f0a.__module_protocol__

__all__ = ['__module_protocol__', 'purecompinterfacetension', 'purecompviscosity']
