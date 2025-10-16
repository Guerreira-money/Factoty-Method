from moto import Moto

class Suzuki(Moto):
    """ConcreteProduct"""
    def __init__(self) -> None:
        super().__init__(nome="Suzuki")
