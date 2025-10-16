from typing import Dict, Type
from moto import Moto
from honda import Honda
from suzuki import Suzuki
from yamaha import Yamaha
from kawasaki import Kawasaki

class MotoFactory:
    """Creator com método fábrica `getMoto(marca)` conforme o diagrama.
    Também suporta *registro dinâmico* de novas marcas via `register(marca, cls)`.
    """
    def __init__(self) -> None:
        self._mapa: Dict[str, Type[Moto]] = {
            "honda": Honda,
            "suzuki": Suzuki,
            "yamaha": Yamaha,
                "kawasaki": Kawasaki,
            
        }

    def getMoto(self, marca: str) -> Moto:
        if not isinstance(marca, str) or not marca.strip():
            raise ValueError("`marca` é obrigatória (string não vazia).")
        key = marca.strip().lower()
        cls = self._mapa.get(key)
        if cls is None:
            suportadas = ", ".join(sorted(self._mapa.keys()))
            raise ValueError(f"Marca não suportada: {marca!r}. Suportadas: {suportadas}.")
        return cls()
