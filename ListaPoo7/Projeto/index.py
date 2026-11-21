from Template.mantercliente import ManterClienteUI
from Template.mantercategoria import ManterCategoriaUI
from Template.manterproduto import ManterProdutoUI
import streamlit as st

class IndexUI:

    def menu_admin():
        op = st.sidebar.selectbox("Menu", ["Clientes", "Categorias", "Produtos"])
        if op == "Clientes": ManterClienteUI.main()
        if op == "Categorias": ManterCategoriaUI.main()
        if op == "Produtos": ManterProdutoUI.main()

    def sidebar():
        IndexUI.menu_admin()

    def main():
        # monta o sidebar
        IndexUI.sidebar()

IndexUI.main()