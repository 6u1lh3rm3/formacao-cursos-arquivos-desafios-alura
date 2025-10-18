from modelos.avaliacao import Avaliacao
from modelos.cardapio.item_cardapio import ItemCardapio

class Restaurante:
    restaurantes = []

    # Método especial '__init__' inicia um objeto com valores
    def __init__(self, nome, categoria):    
        self._nome = nome.title()
        self._categoria = categoria.title()
        self._ativo = False # Atributo 'ativo' privado, só é possível altera-lo pelo método próprio
        self._avaliacao = []
        self._cardapio = []
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f'{self._nome} | {self._categoria}'
    
    # Decorator 'classmethod'
    @classmethod # É uma propriedade que define um método de classe, dessa forma para referenciar a classe basta escrever 'cls' como o exemplo
    def listar_restaurantes(cls):
        print(f'{'Nome do restaurante'.ljust(25)} | {'Categoria'.ljust(25)} | {'Avaliação'.ljust(25)} | Ativo')
        for restaurante in cls.restaurantes:
            print(f'{restaurante._nome.ljust(25)} | {restaurante._categoria.ljust(25)} | {str(restaurante.media_avaliacoes).ljust(25)} | {restaurante.ativo}')

    # Decorator 'property'
    @property # É uma propriedade que representa/tranforma um método no formato de atributo, esse método é utilizado na listagem de restaurantes
    def ativo(self):
        return 'Ativado' if self._ativo else 'Desativado'
    
    # Método de instânica, usado para modificar ou realizar comportamentos do objeto
    def alternar_estado(self):
        self._ativo = not self._ativo

    def receber_avaliacao(self, cliente, nota):
        if 0<= nota <= 5:
            avaliacao = Avaliacao(cliente, nota)
            self._avaliacao.append(avaliacao)

    @property
    def media_avaliacoes(self):
        if not self._avaliacao:
            return '-'
        soma_das_notas = sum(avaliacao._nota for avaliacao in self._avaliacao)
        media = round(soma_das_notas / len(self._avaliacao), 1)
        return media
    
    def adicionar_no_cardapio(self, item):
        if isinstance(item, ItemCardapio):
            self._cardapio.append(item)

    def exibir_cardapio(self):
        print(f'Cardapio do restaurante {self._nome}\n')
        for n, item in enumerate(self._cardapio, start=1):
            if hasattr(item, '_descricao'):
                menssagem = f'{n}. {item._nome.ljust(20)} | R$ {str(item._preco).ljust(20)} | {item._descricao}'
                print(menssagem)
            else:
                menssagem = f'{n}. {item._nome.ljust(20)} | R$ {str(item._preco).ljust(20)} | {item._tamanho}'
                print(menssagem)