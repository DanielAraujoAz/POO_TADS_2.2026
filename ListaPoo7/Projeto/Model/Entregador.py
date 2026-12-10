class Entregador():
    def __init__(self, id, nome, email, fone, senha):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)
    
    def set_id(self, x):
        self.__id = x
    def set_nome(self, x):
        if x == None: raise ValueError("nome nao pode ser vazio")
        self.__nome = x
    def set_email(self, x):
        if x == None: raise ValueError("email nao pode ser vazio")
        self.__email = x
    def set_fone(self, x):
        self.__fone =  x
    def set_senha(self, x):
        if x == None: raise ValueError("senha nao pode ser vazia")
        self.__senha =  x

    def get_id(self) : return self.__id
    def get_nome(self) : return self.__nome
    def get_email(self) : return self.__email
    def get_fone(self) : return self.__fone
    def get_senha(self) : return self.__senha

    def to_json(self):
        return { "id":self.__id, "nome":self.__nome, "email":self.__email,"fone":self.__fone,"senha":self.__senha}

    @staticmethod
    def from_json(dic):
        return Entregador(dic["id"], dic["nome"], dic["email"], dic["fone"], dic["senha"])

    def __str__(self):
        return f"{self.__id}|{self.__nome}|{self.__email}|{self.__fone}"