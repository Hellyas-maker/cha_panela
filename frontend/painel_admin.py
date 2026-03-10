import streamlit as st
import pandas as pd


def tela():

    senha_correta = st.secrets["ADMIN_PASSWORD"]

    st.title("Painel Administrativo")

    senha = st.text_input("Digite a senha", type="password")

    if senha == senha_correta:

        st.success("Acesso liberado")

        st.header("Painel do Evento")

        st.subheader("Convidados confirmados")

        import os

        if os.path.exists("database/convidados.csv"):

            try:
                convidados = pd.read_csv("database/convidados.csv")
                st.dataframe(convidados)

            except:
                st.info("Ainda não há convidados confirmados.")

        else:
            st.info("Arquivo de convidados ainda não existe.")

        st.subheader("Presentes escolhidos")

        presentes = pd.read_csv("database/presentes.csv")

        presentes = presentes.sort_values(
            by="escolhido_por",
            na_position="last"
        )

        st.dataframe(presentes)
        
    else:

        st.warning("Digite a senha para acessar a agenda.")

