import streamlit as st
import pandas as pd
import time
from service import Service

class ManterEntregadorUI:
    def main():
        st.header("Cadastro de Entregadores")
        tab1, tab2, tab3, tab4, tab5 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir", "Distribuir Entrega"])
        with tab1: ManterEntregadorUI.listar()
        with tab2: ManterEntregadorUI.inserir()
        with tab3: ManterEntregadorUI.atualizar()
        with tab4: ManterEntregadorUI.excluir()
        with tab5: ManterEntregadorUI.distribuir_entrega()

    def listar():
        Entregadores = Service.entregador_listar()
        if len(Entregadores) == 0: st.write("Nenhum Entregador cadastrado")
        else:
            list_dic = []
            for obj in Entregadores: list_dic.append(obj.to_json())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)

    def inserir():
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")
        if st.button("Inserir"):
            try:
                Service.entregador_inserir(nome, email, fone, senha)
                st.success("Entregador inserido com sucesso")
            except ValueError as erro:
                st.write(erro)
                time.sleep(2)
                st.rerun()

    def atualizar():
        Entregadors = Service.entregador_listar()
        if len(Entregadors) == 0: st.write("Nenhum Entregador cadastrado")
        else:
            op = st.selectbox("Atualização de Entregadores", Entregadors)
            nome = st.text_input("Novo nome", op.get_nome())
            email = st.text_input("Novo e-mail", op.get_email())
            fone = st.text_input("Novo fone", op.get_fone())
            senha = st.text_input("Nova senha", op.get_senha())
            try:
                if st.button("Atualizar"):
                    id = op.get_id()
                    Service.entregador_atualizar(id, nome, email, fone, senha)
                    st.success("Entregador atualizado com sucesso")
                    time.sleep(2)
                    st.rerun()
            except Exception as erro:
                st.write(erro)
                time.sleep(2)
                st.rerun()

    def excluir():
        Entregadores = Service.entregador_listar()
        if len(Entregadores) == 0: st.write("Nenhum Entregador cadastrado")
        else:
            op = st.selectbox("Exclusão de Entregadors", Entregadores)
            if st.button("Excluir"):
                try:
                    id = op.get_id()
                    Service.entregador_excluir(id)
                    st.success("Entregador excluído com sucesso")
                except Exception as erro:
                    st.write(erro)
                    time.sleep(2)
                    st.rerun()

    def distribuir_entrega():
        Lista = Service.venda_listar()
        Entregadores = Service.entregador_listar()
        Entregas = []
        for obj in Lista:
            if (obj.get_situacao_entrega() == 0) and (obj.get_id_entregador() == 0) and (obj.get_situacao_entrega() == 1):
                Entregas.append(obj)
        if len(Entregas) == 0: st.write("Nenhuma Venda cadastrada")
        else:
            op1 = st.selectbox("Entregas a realizar", Entregas)
            op2 = st.selectbox("Entregador", Entregadores)
            if st.button("Confirmar distribuição"):
                Service.venda_atualizar(op1.get_id(),op1.get_data(),op1.get_situacao(),op1.get_total(),op1.get_id_cliente(),op1.get_situacao_entrega(),op2.get_id())
                st.success("Venda distribuida")
                time.sleep(2)
                st.rerun()
            