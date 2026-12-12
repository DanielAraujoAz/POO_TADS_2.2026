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

    def iniciar_carrinho():
        id_cliente = Service.cliente_listar_email(st.session_state["usuario_email"]).get_id()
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
            else:                    
                obj = Service.venda_inserir(datetime.datetime.today(), id_cliente)
                st.session_state["venda_id"] = obj.get_id()
    
    def inserir():
        id_cliente = Service.cliente_listar_email(st.session_state["usuario_email"]).get_id()
        ManterCarrinhoUI.iniciar_carrinho()
        produtos = Service.produto_listar()
        qtd = st.number_input("Informe a quantidade",step=1)
        op = st.selectbox("Produto selecionado", produtos)
        preco = op.get_preco()
        id_produto = op.get_id()
        id_venda = st.session_state["venda_id"]
        if st.button("comprar"):
            try:
                Service.vendaitem_inserir(qtd, preco, id_venda, id_produto)
                st.success("Produto inserido com sucesso")
            except ValueError as erro:
                st.write(erro)
                time.sleep(2)
                st.rerun()

    def comprar():
        ManterCarrinhoUI.iniciar_carrinho()
        if "venda_id" not in st.session_state:
            st.write("carrinho não existe")
        x = Service.vendaitem_listar()
        vendaitens = []
        for i in x:
            if i.get_id_venda() == st.session_state["venda_id"]:
                vendaitens.append(i)
        st.write("Carrinho:")
        for j in vendaitens:
            obj = Service.produto_listar_id(j.get_id_produto())
            st.write(f"descricao = {obj.get_descricao()}")
            st.write(f"preco = {obj.get_preco()}")
            st.write(f"estoque = {obj.get_estoque()}")
            st.write(f"itens comprados = {j.get_qtd()}")
            id_categoria = obj.get_id_categoria()
            st.write(f"categoria = {Service.categoria_listar_id(id_categoria).get_descricao()}")
            st.image(obj.get_imagem(),width=250)
        if st.button("Comprar carrinho"):
            obj = Service.venda_listar_id(st.session_state["venda_id"])
            Service.venda_atualizar(obj.get_id(),obj.get_data(),1,Service.atualizar_total(obj.get_id()),obj.get_id_cliente(),obj.get_situacao_entrega(),obj.get_id_entregador())
            del st.session_state["venda_id"]
            for ii in vendaitens:
                prod = Service.produto_listar_id(ii.get_id_produto())
                Service.produto_atualizar(prod.get_id(),prod.get_descricao(),prod.get_preco(),prod.get_estoque()-ii.get_qtd(),prod.get_id_categoria(),prod.get_imagem())
                time.sleep(2)
                st.rerun()
         
    def remover():
        ManterCarrinhoUI.iniciar_carrinho()
        if "venda_id" not in st.session_state:
            st.write("carrinho não existe")
        x = Service.vendaitem_listar()
        vendaitens = []
        for obj in x:
            if obj.get_id_venda() == st.session_state["venda_id"]:
                vendaitens.append(obj)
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
        xx = Service.venda_listar()
        compras = []
        for ii in xx:
            if (ii.get_id_cliente() == st.session_state["usuario_id"]) and (ii.get_situacao() == 1):
                compras.append(ii)
        op = st.selectbox("Compras", compras)
        x = Service.vendaitem_listar()
        vendaitens = []
        for i in x:
            if i.get_id_venda() == op.get_id():
                vendaitens.append(i)
        st.write("Itens na compra:")
        for j in vendaitens:
            obj = Service.produto_listar_id(j.get_id_produto())
            st.write(f"descricao = {obj.get_descricao()}")
            st.write(f"preco = {obj.get_preco()}")
            st.write(f"estoque = {obj.get_estoque()}")
            st.write(f"itens comprados = {j.get_qtd()}")
            id_categoria = obj.get_id_categoria()
            st.write(f"categoria = {Service.categoria_listar_id(id_categoria).get_descricao()}")
            st.image(obj.get_imagem(),width=250)     
            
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
