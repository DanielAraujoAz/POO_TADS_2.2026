from Template.mantercliente import ManterClienteUI
from Template.mantercategoria import ManterCategoriaUI
from Template.manterproduto import ManterProdutoUI
from Template.mantercarrinho import ManterCarrinhoUI
from Template.loginUI import LoginUI
from Template.perfilclienteUI import PerfilClienteUI

import streamlit as st

class IndexUI:
    def menu_admin():
        op = st.sidebar.selectbox("Menu Admin", ["Clientes", "Categorias", "Produtos"])
        if op == "Clientes": ManterClienteUI.main()
        if op == "Categorias": ManterCategoriaUI.main()
        if op == "Produtos": ManterProdutoUI.main()

    def menu_cliente():
        op = st.sidebar.selectbox("Menu Cliente", ["Meus Dados","inserir item no carrinho"])
        if op == "Meus Dados": PerfilClienteUI.main()
        if op == "inserir item no carrinho": ManterCarrinhoUI.main()

    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Criar Conta", "Entrar"])
        if op == "Criar Conta": ManterClienteUI.inserir()
        if op == "Entrar": LoginUI.main()

    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            del st.session_state["usuario_email"]
            del st.session_state["usuario_id"]
            st.rerun()
  
    def sidebar():
        if "usuario_email" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            admin = st.session_state["usuario_email"] == "admin"
            if admin: IndexUI.menu_admin()
            else: IndexUI.menu_cliente()
            IndexUI.sair_do_sistema()

    def main():
        # monta o sidebar
        IndexUI.sidebar()

IndexUI.main()