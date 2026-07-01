from dataclasses import dataclass,field
from .building import Building
@dataclass
class Project:
    name:str=''
    buildings:list[Building]=field(default_factory=list)
