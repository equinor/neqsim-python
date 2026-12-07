
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

from jneqsim import _p_d36e437cfb79 as wettedwallcolumndata
import jneqsim._p_d36e437cfb79
import typing



class ExperimentalEquipmentData:
    def __init__(self): ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.statistics.experimentalequipmentdata")``.

    ExperimentalEquipmentData: typing.Type[ExperimentalEquipmentData]
    wettedwallcolumndata: jneqsim._p_d36e437cfb79.__module_protocol__

__all__ = ['ExperimentalEquipmentData', '__module_protocol__', 'wettedwallcolumndata']
