from moto_factory import MotoFactory
from moto import Moto

def main() -> None:
    fabrica = MotoFactory()
    for marca in ["Honda", "Suzuki", "Yamaha", "Kawasaki"]:
        moto = fabrica.getMoto(marca)
        print(f"Marca solicitada: {marca:6s} | Product: {type(moto).__name__:6s} | getNome(): {moto.getNome()}")

    # Exemplo de marca não suportada (gera erro controlado)
    try:
        fabrica.getMoto("Ducati")
    except Exception as e:
        print("Erro esperado:", e)

if __name__ == "__main__":
    main()