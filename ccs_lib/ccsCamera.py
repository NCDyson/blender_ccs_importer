from .utils.PyBinaryReader.binary_reader import *
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .ccs import *

class ccsCamera(BrStruct):
    name: str
    type: str
    path: str
    fov: float

    def __init__(self):
        self.name = ''
        self.type = "Camera"
        self.path = ''
        self.fov = 45
    
    def __br_read__(self, br: BinaryReader, indexTable: 'ccsIndex', version: int):
        self.index = br.read_uint32()
        self.name = indexTable.Names[self.index][0]
        self.path = indexTable.Names[self.index][1]
    
    def __br_write__(self, br: BinaryReader, version: int):
        br.write_uint32(self.index)

    def finalize(self, chunks):
        pass