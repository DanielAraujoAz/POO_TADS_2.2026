import streamlit as st
import pandas as pd
import time
from service import Service

class ManterProdutoUI:
    def main():
        st.header("Cadastro de produtos")
        tab1, tab2, tab3, tab4, tab5 = st.tabs(["Listar", "Inserir", "Atualizar", "Reajustar Preco", "Excluir"])
        with tab1: ManterProdutoUI.listar()
        with tab2: ManterProdutoUI.inserir()
        with tab3: ManterProdutoUI.atualizar()
        with tab4: ManterProdutoUI.reajustar()
        with tab5: ManterProdutoUI.excluir()

    def listar():
        produtos = Service.produto_listar()
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        for obj in produtos:
            st.write(f"descricao = {obj.get_descricao()}")
            st.write(f"preco = {obj.get_preco()}")
            st.write(f"estoque = {obj.get_estoque()}")
            id_categoria = obj.get_id_categoria()
            st.write(f"categoria = {Service.categoria_listar_id(id_categoria).get_descricao()}")
            st.image(obj.get_imagem(),width=250)

    def inserir():
        categorias = Service.categoria_listar()
        desc = st.text_input("Informe a descricao")
        preco = st.number_input("Informe o preco")
        estoque = st.number_input("Informe o estoque",step=1)
        op = st.selectbox("Categoria a que pertence", categorias)
        imagem = st.text_input("informe o caminho da imagem", "Assets/")
        id_categoria = op.get_id()
        if st.button("Inserir"):
            try:
                Service.produto_inserir(desc, preco, estoque, id_categoria, imagem)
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
            preco = st.number_input("Novo preco", op.get_preco())
            estoque = st.number_input("Novo estoque", op.get_estoque(),step=1)
            opt = st.selectbox("Nova categoria a que pertence", categorias)
            id_categoria = opt.get_id()
            imagem = st.text_input("informe o caminho da nova imagem", op.get_imagem())
            if st.button("Atualizar"):
                id = op.get_id()
                Service.produto_atualizar(id, desc, preco, estoque, id_categoria, imagem)
                st.success("produto atualizado com sucesso")
                time.sleep(2)
                st.rerun()
    
    def reajustar():
        x = st.number_input("Valor a reajustar",min_value=0.01)
        if st.button("Reajustar preço"):
            Service.produto_reajustar(x)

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