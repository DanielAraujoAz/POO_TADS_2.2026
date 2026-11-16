class Venda():
    def __init__(self,id ,data, carrinho, total, id_cliente):
        self.set_id(id)
        self.set_data(data)
        self.set_carrinho(carrinho)
        self.set_total(total)
        self.set_id_cliente(id_cliente)

    def set_id(self, x):
        self.__id = x
    def set_data(self, x):
        self.__data = x
    def set_carrinho(self,x):
        self.__carrinho = x
    def set_total(self,x):
        self.__total = x
    def set_id_cliente(self,x):
        self.__id_cliente = x

    def get_id(self):
        return self.__id
    def get_data(self):
        return self.__data
    def get_carrinho(self,):
        return self.__carrinho
    def get_total(self,):
        return self.__total
    def get_id_cliente(self,):
        return self.__id_cliente

    def to_json(self):
        return { "id":self.__id,"data":self.__data,"carrinho":self.__carrinho,"total":self.__total,"id_cliente":self.__id_cliente}

    @staticmethod
    def from_json(dic):
        return Venda(dic["id"], dic["data"],dic["carrinho"],dic["total"],dic["id_cliente"])

    def __str__(self):
        return f"id = {self.__id} | data = {self.__data} | carrinho = {self.__carrinho} | total = {self.__total} | id_cliente = {self.__id_cliente}"