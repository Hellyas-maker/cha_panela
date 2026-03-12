import streamlit as st
import base64

def tela():

    # abrir imagem e converter para base64
    with open("assets/cha_panela.jpg", "rb") as img_file:
        img_base64 = base64.b64encode(img_file.read()).decode()

    st.markdown(f"""
    <link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:wght@500&display=swap" rel="stylesheet">

    <style>

    .banner {{
        position: relative;
        text-align: center;
        color: white;
    }}

    .banner img {{
        width: 100%;
        border-radius: 10px;
    }}
    
    .banner::after {{
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;

        /* sombra suave */
        background: rgba(0, 0, 0, 0.35);

        border-radius: 10px;
    }}
                

    .banner-texto {{
        position:absolute;
        top:50%;
        left:50%;
        transform:translate(-50%,-50%);
        z-index:2;
        text-align:center;
        width:100%;
        white-space:nowrap;
    }}

    </style>

    <div class="banner">
        <img src="data:image/jpeg;base64,{img_base64}">
        <div class="banner-texto">
            <p style="font-family:'Great Vibes',cursive;font-size:clamp(40px, 8vw, 120px);margin:0;text-shadow:3px 3px 12px rgba(0,0,0,0.6);">
            Chá de Panela
            </p>
        <div>
            <p style="font-family:'Playfair Display',serif;font-size:clamp(20px, 4vw, 60px);margin:0;text-shadow:3px 3px 12px rgba(0,0,0,0.6);">Joice & Matheus</p>
        </div>
    </div>

    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown(
        '<p style="text-align:center;font-size:20px;">Estamos muito felizes em celebrar esse momento especial com você!</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p style="text-align:center;font-size:18px;">🎁 Escolha um presente<br>👥 Confirme sua presença<br>💖 Participe desse dia especial</p>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col2:
        st.markdown("### 📅 Informações")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("📆 **Data:** 18/04/2026")
        
    with col2:
        st.write("⏰ **Horário:** 15:00")

    with col3:
        st.write("📍 **Local:** Casa da Noiva")