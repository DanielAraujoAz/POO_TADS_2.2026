class Usuario():
    def __init__(self,email ,senha):
        self.set_email(email)
        self.set_senha(senha)

    def set_email(self, x):
        self.__email = x
    def set_senha(self, x):
        self.__senha = x

    def get_email(self):
        return self.__email
    def get_senha(self):
        return self.__senha

    def to_json(self):
        return { "email":self.__email,"senha":self.__senha}

    @staticmethod
    def from_json(dic):
        return Usuario(dic["email"], dic["senha"])

    def __str__(self):
        return f"email = {self.__email} | senha = {self.__senha}"