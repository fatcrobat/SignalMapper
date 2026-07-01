from dataclasses import dataclass,field
from .measurement import Measurement
@dataclass
class Floor:
    name:str=''
    image:str=''
    tab:str=''
    measurements:list[Measurement]=field(default_factory=list)
