
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

from jneqsim import _p_fa0f104c3c6c as readdatafromfile
import jneqsim._p_fa0f104c3c6c
from jneqsim.statistics.experimentalsamplecreation import samplecreator as samplecreator
import jneqsim.statistics.experimentalsamplecreation.samplecreator
import typing


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.statistics.experimentalsamplecreation")``.

    readdatafromfile: jneqsim._p_fa0f104c3c6c.__module_protocol__
    samplecreator: jneqsim.statistics.experimentalsamplecreation.samplecreator.__module_protocol__

__all__ = ['__module_protocol__', 'readdatafromfile', 'samplecreator']
