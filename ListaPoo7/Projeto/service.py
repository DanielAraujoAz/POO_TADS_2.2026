from Model.Cliente import Cliente
from Model.ClienteDAO import ClienteDAO

from Model.Categoria import Categoria
from Model.CategoriaDAO import CategoriaDAO

from Model.Entregador import Entregador
from Model.EntregadorDAO import EntregadorDAO

from Model.Produto import Produto
from Model.ProdutoDAO import ProdutoDAO

from Model.Venda import Venda
from Model.VendaDAO import VendaDAO

from Model.Vendaitem import Vendaitem
from Model.VendaitemDAO import VendaitemDAO

from random import randint

class Service:
    @staticmethod
    def cliente_inserir(nome,email,fone,senha):
        fim = 0
        id = randint(1,99999999)
        if (Service().cliente_listar_email(email) == None):
            while fim == 0:
                if Service().cliente_listar_id(id) == None:
                    obj = Cliente(id,nome,email,fone,senha)  
                    ClienteDAO().inserir(obj)
                    fim = 1
                else:
                    id = randint(1,99999999)
            return True
        else:
            return False

    @staticmethod
    def cliente_listar():
        return ClienteDAO().listar()
    
    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)

    @staticmethod
    def cliente_listar_email(email):
        return ClienteDAO().listar_email(email)

    @staticmethod
    def cliente_validar_senha(email,senha):
        obj = Service().cliente_listar_email(email)
        if obj != None:
            return obj.get_senha() == senha
        else:
            return False

    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        if (Service().cliente_listar_email(email) != None) and (Service().cliente_listar_email(email).get_id() != id):
            raise Exception("email ja existe")
        obj = Cliente(id,nome,email,fone, senha)
        ClienteDAO().atualizar(obj)

    @staticmethod
    def cliente_excluir(id):
        Carrinhos = Service.venda_listar()
        for obj in Carrinhos:
            if obj.get_id_cliente() == id:
                raise Exception("Cliente possue vendas cadastradas")
        ClienteDAO().excluir(id)

    #--------------------------------------------------------------    

    @staticmethod
    def categoria_inserir(desc):
        fim = 0
        Categorias = Service.categoria_listar()
        for obj in Categorias:
            if obj.get_descricao() == desc: raise ValueError("Descrição ja existe")
        id = randint(1,99999999)
        while fim == 0:
            if Service().categoria_listar_id(id) == None:
                obj = Categoria(id, desc)
                CategoriaDAO().inserir(obj)
                fim = 1
            else:
                id = randint(1,99999999)

    @staticmethod
    def categoria_listar():
        return CategoriaDAO().listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO().listar_id(id)

    @staticmethod
    def categoria_atualizar(id, desc):
        obj = Categoria(id, desc)
        CategoriaDAO().atualizar(obj)

    @staticmethod
    def categoria_excluir(id):
        produtos = Service.produto_listar()
        for obj in produtos:
            if obj.get_id_categoria() == id:
                raise Exception("Categoria possue produtos cadastrados")
        CategoriaDAO().excluir(id)

    #-------------------------------------------------------------- 

    @staticmethod
    def entregador_inserir(nome,email,fone,senha):
        fim = 0
        id = randint(1,99999999)
        if (Service().entregador_listar_email(email) == None):
            while fim == 0:
                if Service().entregador_listar_id(id) == None:
                    obj = Entregador(id,nome,email,fone,senha)  
                    EntregadorDAO().inserir(obj)
                    fim = 1
                else:
                    id = randint(1,99999999)
            return True
        else:
            return False

    @staticmethod
    def entregador_listar():
        return EntregadorDAO().listar()
    
    @staticmethod
    def entregador_listar_id(id):
        return EntregadorDAO().listar_id(id)

    @staticmethod
    def entregador_listar_email(email):
        return EntregadorDAO().listar_email(email)

    @staticmethod
    def entregador_validar_senha(email,senha):
        obj = Service().entregador_listar_email(email)
        if obj != None:
            return obj.get_senha() == senha
        else:
            return False

    @staticmethod
    def entregador_atualizar(id, nome, email, fone, senha):
        if (Service().entregador_listar_email(email) != None) and (Service().entregador_listar_email(email).get_id() != id):
            raise Exception("email ja existe")
        obj = Entregador(id,nome,email,fone, senha)
        EntregadorDAO().atualizar(obj)

    @staticmethod
    def entregador_excluir(id):
        Carrinhos = Service.venda_listar()
        for obj in Carrinhos:
            if obj.get_id_entregador() == id:
                raise Exception("Entregador possue vendas cadastradas")
        EntregadorDAO().excluir(id)

    #-------------------------------------------------------------- 

    @staticmethod
    def produto_inserir(desc, preco, estoque, id_categoria, imagem):
        fim = 0
        Produtos = Service.produto_listar()
        for obj in Produtos:
            if obj.get_descricao() == desc: raise ValueError("Descrição ja existe")
        id = randint(1,99999999)
        while fim == 0:
            if Service().produto_listar_id(id) == None:
                obj = Produto(id ,desc, preco, estoque, id_categoria, imagem) 
                ProdutoDAO().inserir(obj)
                fim = 1
            else:
                id = randint(1,99999999)

    @staticmethod
    def produto_listar():
        return ProdutoDAO().listar()
        
    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO().listar_id(id)
        
    @staticmethod
    def produto_atualizar(id ,desc, preco, estoque, id_categoria, imagem):
        obj = Produto(id ,desc, preco, estoque, id_categoria, imagem)
        ProdutoDAO().atualizar(obj)

    @staticmethod
    def produto_reajustar(x):
        if x >= 0:
            raise ValueError("Não pode reajustar por zero ou valor negativo")
        Produtos = Service.produto_listar()
        for obj in Produtos:
            obj.set_preco(obj.get_preco()*x)
    
    @staticmethod
    def produto_excluir(id):
        Vendaitens = Service.vendaitem_listar()
        for obj in Vendaitens:
            if obj.get_id_produto() == id:
                raise Exception("Produto incluido em carrinhos ou vendas")
        ProdutoDAO().excluir(id)

    #--------------------------------------------------------------

    @staticmethod
    def venda_inserir(data, id_cliente):
        fim = 0
        id = randint(1,99999999)
        while fim == 0:
            if Service().venda_listar_id(id) == None:        
                obj = Venda(id ,data,0,0 , id_cliente,0,0) 
                VendaDAO().inserir(obj)
                return obj
                fim = 1
            else:
                id = randint(1,99999999)
        
    
    @staticmethod
    def venda_listar():
        return VendaDAO().listar()
            
    @staticmethod
    def venda_listar_id(id):
        return VendaDAO().listar_id(id)
            
    @staticmethod
    def venda_atualizar(id ,data, situacao, total, id_cliente, situacao_entrega, id_entregador):
        obj = Venda(id ,data, situacao, total, id_cliente, situacao_entrega, id_entregador)
        VendaDAO().atualizar(obj)
        
    @staticmethod
    def venda_excluir(id):
        VendaDAO().excluir(id)

    @staticmethod
    def atualizar_total(id):
        total = 0
        objto = Service.venda_listar_id(id)
        vendaitens  = Service.vendaitem_listar()
        for obj in vendaitens:
            if obj.get_id_venda() == objto.get_id():
                total = total + (obj.get_preco()*obj.get_qtd())
        Service.venda_atualizar(id,objto.get_data(),objto.get_situacao(),total,objto.get_id_cliente(),objto.get_situacao_entrega(),objto.get_id_entregador())
        return total
            
    #--------------------------------------------------------------

    @staticmethod
    def vendaitem_inserir(qtd, preco, id_venda, id_produto):
        fim = 0
        prod = Service.produto_listar_id(id_produto)
        if (prod.get_estoque() < qtd) and (qtd < 1):
            raise ValueError("quantidade negativa ou exede ao estoque")
        id = randint(1,99999999)
        while fim == 0:
            if Service().vendaitem_listar_id(id) == None:
                obj = Vendaitem(id ,qtd, preco, id_venda, id_produto) 
                VendaitemDAO().inserir(obj)
                Service.atualizar_total(id_venda)
                fim = 1
            else:
                id = randint(1,99999999)
            
    @staticmethod
    def vendaitem_listar():
        return VendaitemDAO().listar()
                
    @staticmethod
    def vendaitem_listar_id(id):
        return VendaitemDAO().listar_id(id)
                
    @staticmethod
    def vendaitem_atualizar(id ,qtd, preco, id_venda, id_produto):
        obj = Vendaitem(id ,qtd, preco, id_venda, id_produto)
        VendaitemDAO().atualizar(obj)
            
    @staticmethod
    def vendaitem_excluir(id):
        idv = Service.vendaitem_listar_id(id).get_id_venda()
        if Service.venda_listar_id(idv).get_situacao() == 1:
            raise Exception("item incluido em uma compra")
        VendaitemDAO().excluir(id)

    #--------------------------------------------------------------


