import datetime

class Venda():
    def __init__(self,id ,data, situacao, total, id_cliente, situacao_entrega, id_entregador):
        self.set_id(id)
        self.set_data(data)
        self.set_situacao(situacao)
        self.set_total(total)
        self.set_id_cliente(id_cliente)
        self.set_situacao_entrega(situacao_entrega)
        self.set_id_entregador(id_entregador)

    def set_id(self, x):
        self.__id = x
    def set_data(self, x):
        self.__data = x
    def set_situacao(self,x):
        self.__situacao = x
    def set_total(self,x):
        self.__total = x
    def set_id_cliente(self,x):
        self.__id_cliente = x
    def set_situacao_entrega(self,x):
        self.__situacao_entrega = x
    def set_id_entregador(self, x):
        self.__id_entregador = x

    def get_id(self):
        return self.__id
    def get_data(self):
        return self.__data
    def get_situacao(self,):
        return self.__situacao
    def get_total(self,):
        return self.__total
    def get_id_cliente(self,):
        return self.__id_cliente
    def get_situacao_entrega(self):
        return self.__situacao_entrega
    def get_id_entregador(self):
        return self.__id_entregador

    def to_json(self):
        return { "id":self.__id,"data": self.__data.isoformat() if isinstance(self.__data, datetime.datetime) else self.__data,"situacao":self.__situacao,"total":self.__total,"id_cliente":self.__id_cliente,"situacao_entrega":self.__situacao_entrega,"id_entregador":self.__id_entregador}

    @staticmethod
    def from_json(dic):
        return Venda(dic["id"] , datetime.datetime.fromisoformat(dic["data"]) , dic["situacao"] , dic["total"] , dic["id_cliente"], dic["situacao_entrega"], dic["id_entregador"])

    def __str__(self):
        return f"id = {self.__id} | data = {self.__data} | situacao = {self.__situacao} | total = {self.__total} | id_cliente = {self.__id_cliente}"