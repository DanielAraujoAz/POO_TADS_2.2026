from Model.Usuario import Usuario
import json
class UsuarioDAO:
    def __init__(self):
        self.__arquivo = "Usuarios.json"
        self.__objetos = []
        self.__abrir()
    
    def inserir(self,obj):
        self.__objetos.append(obj)
        self.__salvar()

    def listar(self):
        return self.__objetos
    
    def listar_email(self, email):
        for obj in self.__objetos:
            if obj.get_email() == email: return obj
        return None
    
    def atualizar(self, obj):
        aux = self.listar_email (obj.get_email())
        if aux != None:
            self.__objetos.remove(aux)
            self.__objetos.append(obj)
            self.__salvar()

    def excluir(self, email):
        aux = self.listar_email(email)
        if aux != None:
            self.__objetos.remove(aux)
            self.__salvar()

    def __abrir(self):
        try:
            arquivo = open(self.__arquivo, mode= "r")
            list_dic = json.load(arquivo)
            arquivo.close()
            self.__objetos = []
            for dic in list_dic:
                obj = Usuario.from_json(dic)
                self.__objetos.append(obj)
        except FileNotFoundError:
            self.__objetos = []

    def __salvar(self):
        arquivo = open(self.__arquivo, mode = "w")
        json.dump(self.__objetos, arquivo, default= Usuario.to_json, indent=2)
        arquivo.close()