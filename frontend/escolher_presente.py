import streamlit as st
from backend.presentes import listar_presentes, reservar_presente

def tela():

    st.header("Escolha um presente")

    df = listar_presentes()

    disponiveis = df[df["escolhido_por"].isna()]

    presente = st.selectbox(
        "Escolha",
        disponiveis["presente"]
    )

    nome = st.text_input("Seu nome")

    if st.button("Reservar presente"):

        reservar_presente(presente, nome)

        st.success("Presente reservado!")