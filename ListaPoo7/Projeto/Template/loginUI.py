import streamlit as st
from service import Service
import time

class LoginUI:
    def main():
        st.header("Entrar no Sistema")
        email = st.text_input("informe o email")
        senha = st.text_input("informe a senha", type="password")
        if st.button("Entrar"):
            if Service().cliente_validar_senha(email,senha):
                st.success("Login feito com sucesso")
                st.session_state["usuario_email"] = email
                st.session_state["usuario_id"] = Service.cliente_listar_email(email).get_id()
                st.rerun()
            else:
                st.write("email ou senha invalida")
                  
            