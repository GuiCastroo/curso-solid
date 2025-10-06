import uuid
from typing import List, Optional
from enum import Enum, auto

from aula1.domain.entities.produto import Produto

class CarrinhoStatus(Enum):
    ATIVO = auto()
    FINALIZADO = auto()
    EXPIRADO = auto()


class Carrinho:
    def __init__(self, produtos: List[Produto], carrinho_id: Optional[uuid.uuid4] = None):
        self._produtos = produtos
        self._carrinho_id = carrinho_id
        self._status = CarrinhoStatus.ATIVO

    def get_carrinho_id(self):
        if not self._carrinho_id:
            self._carrinho_id = uuid.uuid4()
        return self._carrinho_id

    def add_novo_produto(self, produto: Produto):
        self._produtos.append(produto)

    def remover_produto(self, produto: Produto):
        self._produtos.remove(produto)

    def _cal_subtotal(self):
        prices = [
            #get_estoque() é o mesmo da aula 2 porém na aula o nome estava is_available(), só o nome que foi alterado.
            #para ficar compatível com a aula 1
            produto.get_preco() for produto in self._produtos if produto.get_estoque()
        ]
        total = sum(prices)
        self._subtotal = total
        return total

    def get_subtotal(self):
        return self._cal_subtotal()

    def get_status(self):
        return self._status

    def switch(self, new_status: CarrinhoStatus):
        self._status = new_status
        return self._status


