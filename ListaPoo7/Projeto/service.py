from Model.Cliente import Cliente
from Model.ClienteDAO import ClienteDAO

from Model.Categoria import Categoria
from Model.CategoriaDAO import CategoriaDAO

from Model.Produto import Produto
from Model.ProdutoDAO import ProdutoDAO

from Model.Venda import Venda
from Model.VendaDAO import VendaDAO

from Model.Vendaitem import Vendaitem
from Model.VendaitemDAO import VendaitemDAO

class Service:
    @staticmethod
    def cliente_inserir(id,nome,email,fone):
        obj = Cliente(id,nome,email,fone) 
        dao = ClienteDAO() 
        dao.inserir(obj)

    @staticmethod
    def cliente_listar():
        return ClienteDAO().listar()
    
    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)
    
    @staticmethod
    def cliente_atualizar(id, nome, email, fone):
        obj = Cliente(id,nome,email,fone)
        ClienteDAO().atualizar(obj)

    @staticmethod
    def cliente_excluir(id):
        ClienteDAO().excluir(id)

    #--------------------------------------------------------------    

    @staticmethod
    def categoria_inserir(id,desc):
        obj = Categoria(id, desc)
        CategoriaDAO().inserir(obj)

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
        CategoriaDAO().excluir(id)

    #-------------------------------------------------------------- 

    @staticmethod
    def produto_inserir(id ,desc, preco, estoque, id_categoria):
        obj = Produto(id ,desc, preco, estoque, id_categoria) 
        ProdutoDAO().inserir(obj)
    
    @staticmethod
    def produto_listar():
        return ProdutoDAO().listar()
        
    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO().listar_id(id)
        
    @staticmethod
    def produto_atualizar(id ,desc, preco, estoque, id_categoria):
        obj = Produto(id ,desc, preco, estoque, id_categoria)
        ProdutoDAO().atualizar(obj)
    
    @staticmethod
    def produto_excluir(id):
        ProdutoDAO().excluir(id)

    #--------------------------------------------------------------

    @staticmethod
    def venda_inserir(id ,data, carrinho, total, id_cliente):
        obj = Venda(id ,data, carrinho, total, id_cliente) 
        VendaDAO().inserir(obj)
        
    @staticmethod
    def venda_listar():
        return VendaDAO().listar()
            
    @staticmethod
    def venda_listar_id(id):
        return VendaDAO().listar_id(id)
            
    @staticmethod
    def venda_atualizar(id ,data, carrinho, total, id_cliente):
        obj = Venda(id ,data, carrinho, total, id_cliente)
        VendaDAO().atualizar(obj)
        
    @staticmethod
    def venda_excluir(id):
        VendaDAO().excluir(id)

    #--------------------------------------------------------------

    @staticmethod
    def vendaitem_inserir(id ,qtd, preco, id_venda, id_produto):
        obj = Vendaitem(id ,qtd, preco, id_venda, id_produto) 
        VendaitemDAO().inserir(obj)
            
    @staticmethod
    def vendaitem_listar():
        return VendaitemDAO().listar()
                
    @staticmethod
    def venda_listar_id(id):
        return VendaitemDAO().listar_id(id)
                
    @staticmethod
    def vendaitem_atualizar(id ,qtd, preco, id_venda, id_produto):
        obj = Vendaitem(id ,qtd, preco, id_venda, id_produto)
        VendaitemDAO().atualizar(obj)
            
    @staticmethod
    def vendaitem_excluir(id):
        VendaitemDAO().excluir(id)
