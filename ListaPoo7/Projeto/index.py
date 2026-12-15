from Template.mantercliente import ManterClienteUI
from Template.mantercategoria import ManterCategoriaUI
from Template.manterproduto import ManterProdutoUI
from Template.mantercarrinho import ManterCarrinhoUI
from Template.manterentregador import ManterEntregadorUI
from Template.loginUI import LoginUI
from Template.mantercarrinhoentregador import ManterCarrinhoEntregadorUI
from Template.perfilclienteUI import PerfilClienteUI
from Template.perfilentregadorUI import PerfilEntregadorUI

import streamlit as st

class IndexUI:
    def menu_admin():
        op = st.sidebar.selectbox("Menu Admin", ["Clientes", "Categorias", "Produtos", "Entregador","Visualizar Vendas"])
        if op == "Clientes": ManterClienteUI.main()
        if op == "Categorias": ManterCategoriaUI.main()
        if op == "Produtos": ManterProdutoUI.main()
        if op == "Entregador": ManterEntregadorUI.main()
        if op == "Visualizar Vendas": ManterCarrinhoUI.listar_vendas_admin()

    def menu_cliente():
        op = st.sidebar.selectbox("Menu Cliente", ["Listar Produtos", "Meus Dados","inserir item no carrinho"])
        if op == "Listar Produtos": 
            st.header("Lista de produtos")
            ManterProdutoUI.listar()
        if op == "Meus Dados": PerfilClienteUI.main()
        if op == "inserir item no carrinho": ManterCarrinhoUI.main()

    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Criar Conta","Listar Produtos", "Entrar","Entrar Entregador"])
        if op == "Criar Conta": ManterClienteUI.inserir()
        if op == "Listar Produtos":
            st.header("Lista de produtos") 
            ManterProdutoUI.listar()
        if op == "Entrar": LoginUI.main()
        if op == "Entrar Entregador": LoginUI.login_entregador()

    def menu_entregador():
        op = st.sidebar.selectbox("Menu", ["Meus Dados","Entregas","Se demitir"])
        if op == "Meus Dados": PerfilEntregadorUI.main()
        if op == "Entregas": ManterCarrinhoEntregadorUI.main()
        if op == "Se demitir": PerfilEntregadorUI.se_demitir()


    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            del st.session_state["usuario_email"]
            del st.session_state["usuario_id"]
            del st.session_state["usuario_tipo"]
            if "venda_id" in st.session_state:
                del st.session_state["venda_id"]
            st.rerun()
  
    def sidebar():
        if "usuario_email" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            admin = st.session_state["usuario_email"] == "admin"
            if admin:
                IndexUI.menu_admin()
            elif st.session_state["usuario_tipo"] == "Entregador": IndexUI.menu_entregador()
            else: IndexUI.menu_cliente()
            IndexUI.sair_do_sistema()



    def main():
        # monta o sidebar
        IndexUI.sidebar()

IndexUI.main()