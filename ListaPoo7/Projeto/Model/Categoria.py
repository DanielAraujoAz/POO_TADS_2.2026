class Categoria():
    def __init__(self,id ,desc):
        self.set_id(id)
        self.set_descricao(desc)

    def set_id(self, x):
        self.__id = x
    def set_descricao(self, x):
        if x == None: raise ValueError("descricao nao pode ser vazia")
        self.__descricao = x

    def get_id(self):
        return self.__id
    def get_descricao(self):
        return self.__descricao

    def to_json(self):
        return { "id":self.__id,"descricao":self.__descricao}

    @staticmethod
    def from_json(dic):
        return Categoria(dic["id"], dic["descricao"])

    def __str__(self):
        return f"id = {self.__id} | descricao = {self.__descricao}"