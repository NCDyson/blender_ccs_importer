from .utils.PyBinaryReader.binary_reader import *
from .Anms import anmChunkReader, anmChunkWriter
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .ccs import *
    from .Anms import *


class ccsAnimation(BrStruct):
    name: str
    type: str
    path: str
    loop: bool
    frameCount: int
    framesSectionSize: int

    objectControllers: list['objectController']
    cameraControllers: list['cameraController']
    morphControllers: list['morphController']
    materialControllers: list['materialController']
    distantLightControllers: list['distantLightController']
    omniLightControllers: list['omniLightController']
    morphs: dict

    

    def __init__(self):
        self.name = ''
        self.type = "Animation"
        self.path = ''
        self.loop = False
        self.frameCount = 0
        
    def __br_read__(self, br: BinaryReader, indexTable: 'ccsIndex', version: int):
        self.index = br.read_uint32()
        self.name = indexTable.Names[self.index][0]
        self.path = indexTable.Names[self.index][1]
        
        self.frameCount = br.read_uint32()
        self.framesSectionSize = br.read_uint32()

        anmChunkReader(self, br, indexTable, version)
    
    
    def __br_write__(self, br: BinaryReader, version: int, sortedChunks):
        br.write_uint32(self.index)
        br.write_uint32(self.frameCount)
        br.write_uint32(self.framesSectionSize)

        #print(f'anmChunk index {self.index}')
        anmChunkWriter(self, br, version, sortedChunks)


    def finalize(self, chunks):
        for objectCtrl in self.objectControllers:
            objectCtrl.finalize(chunks)
        
        for cameraCtrl in self.cameraControllers:
            cameraCtrl.finalize(chunks)
        
        for distantLightCtrl in self.distantLightControllers:
            distantLightCtrl.finalize(chunks)
        
        '''#or directLightCtrl in self.directLightControllers:
            directLightCtrl.finalize(chunks)'''
        
        '''#or spotLightCtrl in self.spotLightControllers:
            dspotLightCtrl.finalize(chunks)'''
        
        for omniLightCtrl in self.omniLightControllers:
            omniLightCtrl.finalize(chunks)

