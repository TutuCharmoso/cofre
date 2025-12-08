from multiprocessing.spawn import spawn_main

from src.item import Item
from src.moeda import Moeda

class Cofre:

    def __init__(self, volumeMaximo: int):
        pass

    def getVolume(self):
        return -1

    def getVolumeMaximo(self):
        return -1

    def getVolumeRestante(self):
        return -1

    def add(self, item: Item):
        return False

    def addMoe(self, moeda: Moeda):
        return False

    def obterItens(self):
        return None

    def obterMoedas(self):
        return -1

    def taInteiro(self):
        return False

    def quebrar(self):
        return False