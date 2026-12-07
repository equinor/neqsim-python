
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import java.lang
import jneqsim.statistics.experimentalequipmentdata
from jneqsim import _p_66566a8c64aa as wettedwallcolumnsamplecreator
import jneqsim._p_66566a8c64aa
import jneqsim.thermo.system
import jneqsim.thermodynamicoperations
import typing



class SampleCreator:
    @typing.overload
    def __init__(self): ...
    @typing.overload
    def __init__(self, systemInterface: jneqsim.thermo.system.SystemInterface, thermodynamicOperations: jneqsim.thermodynamicoperations.ThermodynamicOperations): ...
    def equals(self, object: typing.Any) -> bool: ...
    def getClass(self) -> typing.Type[typing.Any]: ...
    def hashCode(self) -> int: ...
    def notify(self) -> None: ...
    def notifyAll(self) -> None: ...
    def setExperimentalEquipment(self, experimentalEquipmentData: jneqsim.statistics.experimentalequipmentdata.ExperimentalEquipmentData) -> None: ...
    def setThermoSystem(self, systemInterface: jneqsim.thermo.system.SystemInterface) -> None: ...
    def toString(self) -> java.lang.String: ...
    @typing.overload
    def wait(self) -> None: ...
    @typing.overload
    def wait(self, long: int) -> None: ...
    @typing.overload
    def wait(self, long: int, int: int) -> None: ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.statistics.experimentalsamplecreation.samplecreator")``.

    SampleCreator: typing.Type[SampleCreator]
    wettedwallcolumnsamplecreator: jneqsim._p_66566a8c64aa.__module_protocol__

__all__ = ['SampleCreator', '__module_protocol__', 'wettedwallcolumnsamplecreator']
