class Vendaitem():
    def __init__(self,id ,qtd, preco, id_venda, id_produto):
        self.set_id(id)
        self.set_qtd(qtd)
        self.set_preco(preco)
        self.set_id_venda(id_venda)
        self.set_id_produto(id_produto)

    def set_id(self, x):
        self.__id = x
    def set_qtd(self, x):
        if x < 0: raise ValueError("quantidade não pode ser negativo")
        self.__qtd = int(x)
    def set_preco(self,x):
        if x < 0: raise ValueError("preço não pode ser negativo")
        self.__preco = float(x)
    def set_id_venda(self,x):
        self.__id_venda = x
    def set_id_produto(self,x):
        self.__id_produto = x

    def get_id(self):
        return self.__id
    def get_qtd(self):
        return self.__qtd
    def get_preco(self,):
        return self.__preco
    def get_id_venda(self,):
        return self.__id_venda
    def get_id_produto(self,):
        return self.__id_produto

    def to_json(self):
        return { "id":self.__id,"qtd":self.__qtd,"preco":self.__preco,"id_venda":self.__id_venda,"id_produto":self.__id_produto}

    @staticmethod
    def from_json(dic):
        return Vendaitem(dic["id"], dic["qtd"],dic["preco"],dic["id_venda"],dic["id_produto"])

    def __str__(self):
        return f"id = {self.__id} | qtd = {self.__qtd} | preco = {self.__preco} | id_venda = {self.__id_venda} | id_produto = {self.__id_produto}"