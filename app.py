import streamlit as st

from frontend import home
from frontend import confirmar_presenca
from frontend import escolher_presente
from frontend import painel_admin

st.sidebar.title("Menu")

pagina = st.sidebar.radio(
    "Ir para",
    [
        "Home",
        "Confirmar presença",
        "Escolher presente",
        "Admin"
    ]
)

if pagina == "Home":
    home.tela()

elif pagina == "Confirmar presença":
    confirmar_presenca.tela()

elif pagina == "Escolher presente":
    escolher_presente.tela()

elif pagina == "Admin":
    painel_admin.tela()