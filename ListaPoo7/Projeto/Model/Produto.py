class Produto():
    def __init__(self,id ,desc, preco, estoque, id_categoria, imagem):
        self.set_id(id)
        self.set_descricao(desc)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.set_id_categoria(id_categoria)
        self.set_imagem(imagem)

    def set_id(self, x):
        self.__id = x
    def set_descricao(self, x):
        if x == None: raise ValueError("descricao nao pode ser vazia")
        self.__descricao = x
    def set_preco(self,x):
        if x < 0: raise ValueError("preço não pode ser negativo")
        self.__preco = x
    def set_estoque(self,x):
        if x < 0: raise ValueError("estoque não pode ser negativo")
        self.__estoque = x
    def set_id_categoria(self,x):
        self.__id_categoria = x
    def set_imagem(self, x):
        self.__imagem = x

    def get_id(self):
        return self.__id
    def get_descricao(self):
        return self.__descricao
    def get_preco(self,):
        return self.__preco
    def get_estoque(self,):
        return self.__estoque
    def get_id_categoria(self):
        return self.__id_categoria
    def get_imagem(self):
        return self.__imagem

    def to_json(self):
        return { "id":self.__id,"descricao":self.__descricao,"preco":self.__preco,"estoque":self.__estoque,"id_categoria":self.__id_categoria, "imagem":self.__imagem}

    @staticmethod
    def from_json(dic):
        return Produto(dic["id"], dic["descricao"],dic["preco"],dic["estoque"],dic["id_categoria"],dic["imagem"])

    def __str__(self):
        return f"id = {self.__id} | descricao = {self.__descricao} | preco = {self.__preco} | estoque = {self.__estoque} | id_categoria = {self.__id_categoria}"