from dataclasses import dataclass,field
from .floor import Floor
@dataclass
class Building:
    name:str=''
    floors:list[Floor]=field(default_factory=list)
