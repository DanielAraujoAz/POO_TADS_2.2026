import streamlit as st
import pandas as pd
import time
from service import Service
import datetime


class ManterCarrinhoEntregadorUI:
    def main():
        st.header("Carrinho de compra")
        tab1, tab2 = st.tabs(["Visualizar Entregas", "Confirmar Entrega"])
        with tab1: ManterCarrinhoEntregadorUI.Visualizar_entregas()
        with tab2: ManterCarrinhoEntregadorUI.Confirmar_Entregas()

    def Visualizar_entregas():
        Lista = Service.venda_listar()
        Entregas = []
        for obj in Lista:
            if (obj.get_id_entregador() == st.session_state["usuario_id"]) and (obj.get_situacao_entrega() == 0):
                Entregas.append(obj)
        if len(Entregas) == 0: st.write("Nenhuma entrega cadastrada")
        else:
            list_dic = []
            for obj in Entregas: list_dic.append(obj.to_json())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)

    def Confirmar_Entregas():
        Lista = Service.venda_listar()
        Entregas = []
        for obj in Lista:
            if (obj.get_id_entregador() == st.session_state["usuario_id"]) and (obj.get_situacao_entrega() == 0):
                Entregas.append(obj)
        if len(Entregas) == 0:
            st.write("Nenhuma entrega a ser realizada")
        else:
            op = st.selectbox("Entrega a ser confirmada", Entregas)
            if st.button("Confirmar Entrega"):
                id = op.get_id()
                Service.venda_atualizar(id,op.get_data(),op.get_situacao(),op.get_total(),op.get_id_cliente(),1,op.get_id_entregador())
                st.success("Venda confirmada")
                time.sleep(2)
                st.rerun()