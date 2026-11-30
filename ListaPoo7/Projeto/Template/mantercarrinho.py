import streamlit as st
import pandas as pd
import time
from service import Service
import datetime


class ManterCarrinhoUI:
    def main():
        st.header("Carrinho de compra")
        tab1, tab2, = st.tabs(["inserir","remover"])
        with tab1: ManterCarrinhoUI.inserir()
        with tab2: ManterCarrinhoUI.remover()

    def inserir():
        produtos = Service.produto_listar()
        qtd = st.text_input("Informe a quantidade")
        op = st.selectbox("Produto selecionado", produtos)
        preco = op.get_preco()
        id_produto = op.get_id()
        id_cliente = Service.cliente_listar_email(st.session_state["usuario_email"]).get_id()
        if st.button("Inserir"):
            if "venda_id" not in st.session_state:
                obj = Service.venda_inserir(datetime.datetime.today(), id_cliente)
                st.session_state["venda_id"] = obj.get_id()
            id_venda = st.session_state["venda_id"]
            Service.vendaitem_inserir(qtd, preco, id_venda, id_produto)
            st.success("Produto inserido com sucesso")
            time.sleep(2)
            st.rerun()

    def remover():
        if "venda_id" not in st.session_state:
            st.write("carrinho não existe")
            return False
        vendaitens = Service.vendaitem_listar()
        op = st.selectbox("Exclusão de itens no carrinho", vendaitens)
        if st.button("Excluir"):
            id = op.get_id()
            Service.vendaitem_excluir(id)
            st.success("Item no carrinho excluído com sucesso")
            time.sleep(2)
            st.rerun()        

            
                
