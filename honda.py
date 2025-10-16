from moto import Moto

class Honda(Moto):
    """ConcreteProduct"""
    def __init__(self) -> None:
        super().__init__(nome="Honda")
