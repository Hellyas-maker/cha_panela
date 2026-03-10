import streamlit as st
from backend.convidados import salvar_convidado

def tela():

    st.header("Confirmar presença")

    nome = st.text_input("Nome")
    telefone = st.text_input("Telefone")
    quantidade = st.number_input("Quantas pessoas", 1, 10)

    if st.button("Confirmar"):
        
        salvar_convidado(nome, telefone, quantidade)
        
        st.success("Presença confirmada!")