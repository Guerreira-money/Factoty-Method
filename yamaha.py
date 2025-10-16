from moto import Moto

class Yamaha(Moto):
    """ConcreteProduct"""
    def __init__(self) -> None:
        super().__init__(nome="Yamaha")
