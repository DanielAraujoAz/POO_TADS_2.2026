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

    def se_demitir():
        st.header("Se demitir")
        Lista = Service.venda_listar()
        if st.button("se demitir"):
            for obj in Lista:
                if obj.get_id_entregador() == st.session_state["usuario_id"]:
                    Service.venda_atualizar(obj.get_id(),obj.get_data(),obj.get_situacao(),obj.get_total(),obj.get_id_cliente(),obj.get_situacao_entrega(),0)
            Service.entregador_excluir(st.session_state["usuario_id"])
            del st.session_state["usuario_email"]
            del st.session_state["usuario_id"]
            del st.session_state["usuario_tipo"]
            st.rerun()                