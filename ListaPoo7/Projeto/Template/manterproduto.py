import streamlit as st
import pandas as pd
import time
from service import Service

class ManterProdutoUI:
    def main():
        st.header("Cadastro de produtos")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterProdutoUI.listar()
        with tab2: ManterProdutoUI.inserir()
        with tab3: ManterProdutoUI.atualizar()
        with tab4: ManterProdutoUI.excluir()

    def listar():
        produtos = Service.produto_listar()
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            list_dic = []
            for obj in produtos: list_dic.append(obj.to_json())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)

    def inserir():
        categorias = Service.categoria_listar()
        desc = st.text_input("Informe a descricao")
        preco = st.number_input("Informe o preco")
        estoque = st.number_input("Informe o estoque")
        op = st.selectbox("Categoria a que pertence", categorias)
        id_categoria = op.get_id()
        if st.button("Inserir"):
            try:
                Service.produto_inserir(desc, preco, estoque, id_categoria)
                st.success("Produto inserido com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.write(erro)
                time.sleep(2)
                st.rerun()

    def atualizar():
        produtos = Service.produto_listar()
        categorias = Service.categoria_listar()
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            op = st.selectbox("Atualização de produtos", produtos)
            desc = st.text_input("Nova descricao", op.get_descricao())
            preco = st.text_input("Novo preco", op.get_preco())
            estoque = st.text_input("Novo estoque", op.get_estoque())
            opt = st.selectbox("Nova categoria a que pertence", categorias)
            id_categoria = opt.get_id()
            if st.button("Atualizar"):
                id = op.get_id()
                Service.produto_atualizar(id, desc, preco, estoque, id_categoria)
                st.success("produto atualizado com sucesso")
                time.sleep(2)
                st.rerun()

    def excluir():
        produtos = Service.produto_listar()
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            op = st.selectbox("Exclusão de produtos", produtos)
            if st.button("Excluir"):
                try:
                    id = op.get_id()
                    Service.produto_excluir(id)
                    st.success("Produto excluído com sucesso")
                    time.sleep(2)
                    st.rerun()
                except Exception as erro:
                    st.write(erro)
                    time.sleep(2)
                    st.rerun()