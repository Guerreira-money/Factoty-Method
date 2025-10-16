## Este projeto tem base no diagrama fornecido pelo Prof. Carlos Augusto dos Santos Pinheiro
## Autor: Viviane da Costa Ferreira
## RA: 1262429956

# Factory Method - Linguagem Python 

- **Product**: `Moto` (atributo `nome`, método `getNome()`).
- **ConcreteProduct**: `Honda`, `Suzuki`, `Yamaha`.
- **Creator**: `MotoFactory` com método fábrica `getMoto(marca: str) -> Moto`.
- **Cliente**: `DemoMoto.py` com `main()`.

## Como executar

```bash
cd factory-method-python
python DemoMoto.py
# ou
python3 DemoMoto.py
```

## Saída exemplo

```
Marca solicitada: Honda  | Product: Honda  | getNome(): Honda
Marca solicitada: Suzuki | Product: Suzuki | getNome(): Suzuki
Marca solicitada: Yamaha | Product: Yamaha | getNome(): Yamaha
Erro esperado: Marca não suportada: 'Ducati'. Suportadas: honda, suzuki, yamaha.
```

## Observações
- Mantivemos `Moto` como classe **abstrata** e bloqueamos instanciação direta.
- `getMoto(marca)` retorna sempre um `Product` (`Moto`) de uma subclasse concreta.
- Nomes e assinaturas foram ajustados para refletir **literalmente** o diagrama.


## Registro dinâmico de novas marcas
A fábrica agora suporta `register(marca, cls)` para plugar novas marcas sem alterar o core:
```python
from moto_factory import MotoFactory
from moto import Moto

class BMW(Moto):
    def __init__(self) -> None:
        super().__init__(nome="BMW")

f = MotoFactory().register("BMW", BMW)
m = f.getMoto("BMW")
print(m.getNome())  # BMW
```


### Intenção

Fornecer um método fábrica para criar objetos de um tipo genérico (Product), delegando às subclasses ou a um Creator especializado a decisão de qual classe concreta (ConcreteProduct) instanciar. Assim, o cliente depende de abstrações e não conhece (nem chama) construtores concretos.

### Problema que resolve (motivação)

Sem o padrão, o cliente teria new Honda(...), new Suzuki(...) espalhados, ficando acoplado às classes concretas. Isso dificulta manutenção, testes e evolução (ex.: inserir uma nova marca). O Factory Method centraliza a criação e esconde os detalhes de instância.

### Participantes (estrutura)

Product: contrato/abstração que o cliente usa.
No exercício: Moto (Python com nome/getNome).

ConcreteProduct: implementações concretas do Product.
No exercício: Honda, Suzuki, Yamaha, Kawasaki.

Creator: define o método fábrica que retorna Product.
No exercício: MotoFactory:

Python: getMoto(marca: str) -> Moto, com registro dinâmico interno (register("kawasaki", Kawasaki)) para a nova marca.


Cliente: código que solicita instâncias apenas via fábrica.
No exercício: DemoMoto.py (Python).

### Colaboração (fluxo)

O cliente chama o método fábrica (getMoto("Honda") ou create({marca: "Honda", ...})).

A MotoFactory decide qual ConcreteProduct instanciar e retorna um Product.

O cliente usa a API de Moto (ex.: getNome() / ligar()), sem saber qual classe concreta foi criada.

Quando usar:

Quando a criação varia por parâmetro/ambiente/configuração/plugin.

Quando se deseja desacoplar o cliente dos construtores/concretos.

Quando se quer trocar/estender tipos sem alterar o cliente (aderência ao OCP).

### Benefícios

Desacoplamento: o cliente só conhece Product e o método fábrica.

Evolução segura: novas classes podem ser introduzidas sem tocar no cliente.

Testabilidade: fica mais fácil mockar/substituir implementações em testes.

Ponto único de criação: validações, logs e políticas de construção centralizados.

Custos/Trade-offs

Mais classes (produtos concretos + fábrica).

A lógica de criação sai do cliente e precisa ser mantida na fábrica (ou nas subclasses Creator).

Princípios de projeto envolvidos

DIP (Dependency Inversion Principle): cliente depende de abstrações (Moto), não de concretos.

OCP (Open/Closed Principle): é possível adicionar novas marcas sem mudar o cliente.

SRP (Single Responsibility Principle): a criação fica concentrada na fábrica.

Como a “Kawasaki” foi adicionada (sua nova funcionalidade)

Foi criada uma nova classe concreta Kawasaki (como as demais).

Python: a MotoFactory registra internamente a Kawasaki via self.register("kawasaki", Kawasaki). O cliente continua chamando apenas getMoto("Kawasaki").

### Resultado:

A fábrica conhece a nova marca, o cliente não.

Diferenças úteis entre patterns (contexto rápido)

Simple Factory: centraliza criação, mas não é “padrão GoF” formal; costuma ser uma função/objeto estático.

Factory Method (aqui): o método fábrica é um ponto de extensão (subclasses ou registro dinâmico).

Abstract Factory: cria famílias de objetos relacionados (ex.: Moto + Capacete + Peça), garantindo compatibilidade entre eles.

Builder: foca em construção passo a passo de um objeto complexo (não na seleção da classe concreta).

Decisões de design adotadas no projeto

Cliente sem acesso a construtores: toda criação passa pela fábrica.

Invariantes de domínio nas concretas (ex.: marca correta).

Registro dinâmico na fábrica: facilita adicionar tipos sem refatorar cliente.

Validações e mensagens de erro claras (marca ausente, não suportada etc.).





