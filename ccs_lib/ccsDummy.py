from .utils.PyBinaryReader.binary_reader import *
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .ccs import *

class ccsDummyPos(BrStruct):
    name: str
    path: str
    type: str
    position: tuple[float, float, float]

    def __init__(self):
        self.name = ''
        self.path = ''
        self.type = "DummyPos"
        self.position = (0,0,0)
    def __br_read__(self, br: BinaryReader, indexTable: 'ccsIndex', version: int):
        self.index = br.read_uint32()
        self.name = indexTable.Names[self.index][0]
        self.path = indexTable.Names[self.index][1]

        self.position = br.read_float32(3)
    
    def finalize(*args):
        pass

class ccsDummyPosRot(BrStruct):
    name: str
    path: str
    type: str
    position: tuple[float, float, float]
    rotation: tuple[float, float, float]

    def __init__(self):
        self.name = ''
        self.path = ''
        self.type = "DummyPosRot"
        self.position = (0,0,0)
        self.rotation = (0,0,0)
    def __br_read__(self, br: BinaryReader, indexTable: 'ccsIndex', version: int):
        self.index = br.read_uint32()
        self.name = indexTable.Names[self.index][0]
        self.path = indexTable.Names[self.index][1]

        self.position = br.read_float32(3)
        self.rotation = br.read_float32(3)
    
    def finalize(*args):
        pass

    
