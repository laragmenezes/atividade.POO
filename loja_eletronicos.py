class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    def exibir_informacoes(self):
        print("Produto:", self.nome)
        print("Preço: R$", self.preco)
        print("Estoque:", self.estoque)


class Venda:
    def __init__(self, produto_vendido, quantidade):
        self.produto_vendido = produto_vendido
        self.quantidade = quantidade

    def finalizar_venda(self):
        if self.quantidade <= self.produto_vendido.estoque:
            total = self.quantidade * self.produto_vendido.preco
            self.produto_vendido.estoque -= self.quantidade

            print("Venda de", self.produto_vendido.nome, "finalizada.")
            print("Total: R$", total)
        else:
            print("Estoque insuficiente!")


# Teste (igual ao enunciado)
p1 = Produto("Mouse Gamer", 150.0, 10)
venda1 = Venda(p1, 2)
venda1.finalizar_venda()