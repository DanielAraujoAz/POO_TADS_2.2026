import streamlit as st
import pandas as pd
import time
from service import Service
import datetime


class ManterCarrinhoUI:
    def main():
        st.header("Carrinho de compra")
        tab1, tab2, tab3, tab4, tab5 = st.tabs(["inserir","remover","comprar","listar compras","listar vendas"])
        with tab1: ManterCarrinhoUI.inserir()
        with tab2: ManterCarrinhoUI.remover()
        with tab3: ManterCarrinhoUI.comprar()
        with tab4: ManterCarrinhoUI.lista_compras()
        with tab5: ManterCarrinhoUI.lista_vendas()

    def inserir():
        produtos = Service.produto_listar()
        qtd = st.number_input("Informe a quantidade")
        op = st.selectbox("Produto selecionado", produtos)
        preco = op.get_preco()
        id_produto = op.get_id()
        id_cliente = Service.cliente_listar_email(st.session_state["usuario_email"]).get_id()
        if st.button("Inserir"):
            if "venda_id" not in st.session_state:
                if Service.venda_listar() != []:
                    for obj in Service.venda_listar():
                        if (obj.get_id_cliente() == st.session_state["usuario_id"]) and (obj.get_situacao() != 1):
                            st.session_state["venda_id"] = obj.get_id()
                            break
                    if "venda_id" not in st.session_state:
                        obj = Service.venda_inserir(datetime.datetime.today(), id_cliente) 
                        st.session_state["venda_id"] = obj.get_id()
                else:                    
                    obj = Service.venda_inserir(datetime.datetime.today(), id_cliente)
                    st.session_state["venda_id"] = obj.get_id()
            id_venda = st.session_state["venda_id"]
            try:
                Service.vendaitem_inserir(qtd, preco, id_venda, id_produto)
                st.success("Produto inserido com sucesso")
            except ValueError as erro:
                st.write(erro)
                time.sleep(2)
                st.rerun()

    def comprar():
        if "venda_id" not in st.session_state:
            st.write("carrinho não existe")
        vendaitens = Service.vendaitem_listar()
        if st.button("Comprar carrinho"):
            obj = Service.venda_listar_id(st.session_state["venda_id"])
            Service.venda_atualizar(obj.get_id(),obj.get_data(),1,Service.atualizar_total(obj.get_id()),obj.get_id_cliente(),obj.get_situacao_entrega(),obj.get_id_entregador())
            del st.session_state["venda_id"]
         
    def remover():
        if "venda_id" not in st.session_state:
            st.write("carrinho não existe")
        vendaitens = Service.vendaitem_listar()
        op = st.selectbox("Exclusão de itens no carrinho", vendaitens)
        try:
            if st.button("Excluir"):
                id = op.get_id()
                Service.vendaitem_excluir(id)
                st.success("Item no carrinho excluído com sucesso")
                time.sleep(2)
                st.rerun()
        except Exception as erro:
            st.write(erro)
            time.sleep(2)
            st.rerun()  

    def lista_compras():
        compras = Service.venda_listar()
        if len(compras) == 0: st.write("Nenhuma venda cadastrada")
        else:
            list_dic = []
            for obj in compras:
                if (obj.get_situacao() == 1) and (obj.get_id_cliente() == st.session_state["usuario_id"]):
                    list_dic.append(obj.to_json())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)        
            
    def lista_vendas():
        compras = Service.venda_listar()
        if len(compras) == 0: st.write("Nenhuma venda cadastrada")
        else:
            list_dic = []
            for obj in compras:
                if (obj.get_situacao() != 1) and (obj.get_id_cliente() == st.session_state["usuario_id"]):
                    list_dic.append(obj.to_json())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)

    def listar_vendas_admin():
        compras = Service.venda_listar()
        if len(compras) == 0: st.write("Nenhuma venda cadastrada")
        else:
            list_dic = []
            for obj in compras:
                list_dic.append(obj.to_json())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)               
