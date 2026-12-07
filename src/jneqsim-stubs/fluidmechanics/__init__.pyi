
import sys
if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

import java.lang
import jneqsim.fluidmechanics.flowleg
from jneqsim.fluidmechanics import flownode as flownode
import jneqsim.fluidmechanics.flownode
from jneqsim.fluidmechanics import flowsolver as flowsolver
import jneqsim.fluidmechanics.flowsolver
from jneqsim.fluidmechanics import flowsystem as flowsystem
import jneqsim.fluidmechanics.flowsystem
from jneqsim.fluidmechanics import geometrydefinitions as geometrydefinitions
import jneqsim.fluidmechanics.geometrydefinitions
from jneqsim.fluidmechanics import util as util
import jneqsim.fluidmechanics.util
import typing



class FluidMech:
    def __init__(self): ...
    def equals(self, object: typing.Any) -> bool: ...
    def getClass(self) -> typing.Type[typing.Any]: ...
    def hashCode(self) -> int: ...
    def notify(self) -> None: ...
    def notifyAll(self) -> None: ...
    def toString(self) -> java.lang.String: ...
    @typing.overload
    def wait(self) -> None: ...
    @typing.overload
    def wait(self, long: int) -> None: ...
    @typing.overload
    def wait(self, long: int, int: int) -> None: ...


class __module_protocol__(Protocol):
    # A module protocol which reflects the result of ``jp.JPackage("jneqsim.fluidmechanics")``.

    FluidMech: typing.Type[FluidMech]
    flowleg: jneqsim.fluidmechanics.flowleg.__module_protocol__
    flownode: jneqsim.fluidmechanics.flownode.__module_protocol__
    flowsolver: jneqsim.fluidmechanics.flowsolver.__module_protocol__
    flowsystem: jneqsim.fluidmechanics.flowsystem.__module_protocol__
    geometrydefinitions: jneqsim.fluidmechanics.geometrydefinitions.__module_protocol__
    util: jneqsim.fluidmechanics.util.__module_protocol__
