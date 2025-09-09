# 1️⃣ Imports e CSS do fundo
import streamlit as st
import requests
import pandas as pd
import base64

# # --- Fundo da tela ---
# st.markdown(
#     """
#     <style>
#     .stApp {
#         background-image: url("https://images.openai.com/thumbnails/url/zsC_l3icu1mSUVJSUGylr5-al1xUWVCSmqJbkpRnoJdeXJJYkpmsl5yfq5-Zm5ieWmxfaAuUsXL0S7F0Tw4MTvYOSHH3N3d3Sgt2CrRMNzQMcq2s8inKynZJT84yKzbP8XVLdPLIyggsMsoNCdI1znYPdDfMqXC1cFQrBgD_ySjx");
#         background-size: cover;
#         display: flex;
#         justify-content: center;
#         align-items: center;
#         height: 100vh;
#         flex-direction: column;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True
# )


# Isso centraliza vertical e horizontalmente, e coloca a imagem de fundo.

# 2️⃣ Título centralizado
st.markdown("<h1 style='text-align:center; color:black;'>Rick and Morty Explorer</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:black;'>Explore personagens da série com interações!</p>", unsafe_allow_html=True)


# Texto branco para aparecer bem sobre a imagem de fundo.

# 3️⃣ Botões centralizados (um embaixo do outro)
# # Botões centralizados
if st.button("Mostrar Personagens"):
    mostrar_personagens = True
else:
    mostrar_personagens = False

if st.button("Atualizar Dados"):
    atualizar = True
else:
    atualizar = False


# Os botões vão aparecer um embaixo do outro devido ao flex-direction: column no CSS.

# 4️⃣ Consumindo a API
if mostrar_personagens:
    url = "https://rickandmortyapi.com/api/character"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()["results"]

        # Criar tabela com pandas
        personagens = []
        for p in data[:5]:  # mostra 5 primeiros personagens
            personagens.append({
                "Nome": p["name"],
                "Espécie": p["species"],
                "Status": p["status"],
                "Gênero": p["gender"],
                "Localização": p["location"]["name"],
                "Imagem": p["image"]
            })
        df = pd.DataFrame(personagens)

# 5️⃣ Exibição de dados e imagens
#         # Mostrar tabela (sem imagens)
        st.dataframe(df.drop(columns=["Imagem"]))

        # Mostrar imagens
        for i, row in df.iterrows():
            st.image(row["Imagem"], caption=row["Nome"])
    else:
        st.error("Erro ao buscar dados da API")





