from service import Service

class UI:
    @staticmethod
    def main():
        op = None
        while op != 0:
            op = UI.menu()
            if op == 1: UI.cliente_inserir()
            if op == 2: UI.cliente_listar()
            if op == 3: UI.cliente_listar_id()
            if op == 4: UI.cliente_atualizar()
            if op == 5: UI.cliente_excluir()

            if op == 6: UI.categoria_inserir()
            if op == 7: UI.categoria_listar()
            if op == 8: UI.categoria_listar_id()
            if op == 9: UI.categoria_atualizar()
            if op == 10: UI.categoria_excluir()

            if op == 11: UI.produto_inserir()
            if op == 12: UI.produto_listar()
            if op == 13: UI.produto_listar_id()
            if op == 14: UI.produto_atualizar()
            if op == 15: UI.produto_excluir()
            if op == 16: UI.produto_reajustar()
    def menu():
        print("1  = Inserir cliente   | 2  = Listar clientes   | 3  = Procurar cliente   | 4  = Atualizar cliente   | 5  = Excluir cliente ")
        print("6  = Inserir categoria | 7  = Listar Categorias | 8  = Procurar categoria | 9  = Atualizar categoria | 10 = Excluir categoria")
        print("11 = Inserir produto   | 12 = Listar produtos   | 13 = Procurar produto   | 14 = Atualizar produto   | 15 = Excluir produto")
        return int(input("16 = Ajustar Produto   | 0 = Fim: "))
    @staticmethod
    def cliente_inserir():
        id = int(input("insira o id: "))
        nome = input("insira o nome: ")
        email = input("insira o email: ")
        fone = input("insira o telefone: ")
        Service.cliente_inserir(id,nome,email,fone)

    @staticmethod
    def cliente_listar():
        for obj in Service.cliente_listar(): print(obj)

    @staticmethod
    def cliente_listar_id():
        id = int(input("insira o id do cliente a procurar: "))
        for obj in Service().cliente_listar(): 
            if obj.get_id() == id:
                print(obj)

    @staticmethod
    def cliente_atualizar():
        for obj in Service().cliente_listar(): print(obj)
        id = int(input("Informe o id do cliente a ser atualizado: "))
        nome = input("insira o novo nome: ")
        email = input("insira o novo email: ")
        fone = input("insira o novo telefone: ")
        Service.cliente_atualizar(id,nome,email,fone)

    @staticmethod
    def cliente_excluir():
        for obj in Service().cliente_listar(): print(obj)
        id = int(input("Informe o id do cliente a ser excluído: "))
        Service.cliente_excluir(id)

    #--------------------------------------------------------------

    @staticmethod
    def categoria_inserir():
        id = int(input("insira o id: "))
        desc = input("insira a descricao: ")
        Service.categoria_inserir(id,desc)

    @staticmethod
    def categoria_listar():
        for obj in Service.categoria_listar(): print(obj)

    def categoria_listar_id():
        id = int(input("insira o id da categoria a procurar: "))
        for obj in Service().categoria_listar(): 
            if obj.get_id() == id:
                print(obj)

    @staticmethod
    def categoria_atualizar():
        for obj in Service().categoria_listar(): print(obj)
        id = int(input("Informe o id da categoria a ser atualizada: "))
        desc = input("insira a nova descricao: ")
        Service.categoria_atualizar(id, desc)

    def categoria_excluir():
        for obj in Service().categoria_listar(): print(obj)
        id = int(input("Informe o id da categoria a ser excluida: "))
        Service.categoria_excluir(id)

    #--------------------------------------------------------------

    @staticmethod
    def produto_inserir():
        id = int(input("insira o id: "))
        desc = input("insira a descricao: ")
        preco = int(input("insira o preço: "))
        estoque = int(input("insira o estoque: "))
        id_categoria = int(input("insira o id da categoria: "))
        Service.produto_inserir(id,desc,preco,estoque,id_categoria)
    
    @staticmethod
    def produto_listar():
        for obj in Service.produto_listar(): print(obj)

    def produto_listar_id():
        id = int(input("insira o id do produto a procurar: "))
        for obj in Service().produto_listar(): 
            if obj.get_id() == id:
                print(obj)
    
    @staticmethod
    def produto_atualizar():
        for obj in Service().produto_listar(): print(obj)
        id = int(input("Informe o id do produto a ser atualizado: "))
        desc = input("insira a nova descricao: ")
        preco = float(input("insira o novo preço: "))
        estoque = int(input("insira o novo estoque: "))
        id_categoria = int(input("insira o novo id da categoria: "))
        Service.produto_atualizar(id,desc,preco,estoque,id_categoria)
    
    def produto_excluir():
        for obj in Service().produto_listar(): print(obj)
        id = int(input("Informe o id do produto a ser excluido: "))
        Service.produto_excluir(id)

    @staticmethod
    def produto_reajustar():
        id = int(input("Informe o id do produto a ser reajustado: "))
        mult = float(input("insira o valor pelo qual o preço sera multiplicado: "))
        for obj in Service().produto_listar():
            if obj.get_id() == id:
                Service.produto_atualizar(obj.get_id(),obj.get_descricao(),(obj.get_preco()*mult),obj.get_estoque(),obj.get_id_categoria())

    #--------------------------------------------------------------

UI.main()