from moto import Moto

class Kawasaki(Moto):
    """ConcreteProduct"""
    def __init__(self) -> None:
        super().__init__(nome="Kawasaki")
