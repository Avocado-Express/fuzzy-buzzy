from enum import Enum
from typing import Optional, Tuple
from abc import ABC, abstractmethod


class CoreMode(Enum):
    ANY = "any"
    SCALE = "scale"
    FIXED = "fixed"


CoreOption = Tuple[CoreMode, Optional[int]]


class BaseConfig(ABC):
    @abstractmethod
    def get_core_requirements(self) -> CoreOption:
        pass



class FuzzRun():
    pass