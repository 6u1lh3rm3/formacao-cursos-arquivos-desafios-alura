from modelos.restaurante import Restaurante
from modelos.cardapio.bebidas import Bebidas
from modelos.cardapio.prato import Prato

restaurante_praca = Restaurante('praça', 'gourmet')

bebida_suco = Bebidas('Suco de Melancia', 5, 'Grande')
prato_paonzinho = Prato('Paozinho', 2, 'O melhor pão da cidade')

bebida_suco.aplicar_desconto()
prato_paonzinho.aplicar_desconto()

restaurante_praca.adicionar_no_cardapio(bebida_suco)
restaurante_praca.adicionar_no_cardapio(prato_paonzinho)

def main():
    restaurante_praca.exibir_cardapio()

if __name__ == '__main__':
    main()