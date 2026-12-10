import streamlit as st
from service import Service
import time

class PerfilEntregadorUI:
    def main():
        st.header("Meus Dados")
        op = Service.entregador_listar_email(st.session_state["usuario_email"])
        nome = st.text_input("Novo nome", op.get_nome())
        email = st.text_input("Novo e-mail", op.get_email())
        fone = st.text_input("Novo fone", op.get_fone())
        senha = st.text_input("Nova senha", op.get_senha(), type="password")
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