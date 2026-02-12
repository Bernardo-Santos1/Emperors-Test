import streamlit as st
from assets_manager import IMAGES

class Player:

    def __init__(self, nome, classe, força, agilidade, vigor, vontade, instinto, nucleos, rank):
        self.nome = nome
        self.classe = classe
        self.força = força
        self.agilidade = agilidade
        self.vigor = vigor
        self.vontade = vontade
        self.instinto = instinto
        self.nucleos = nucleos
        self.rank = rank

    def status(self, coluna):
        with coluna:
            st.image(IMAGES[self.nome], use_container_width=True)
            st.markdown(f"""
                        <div style="
                            border: 2px solid #FFD700;
                            border-radius: 10px;
                            width: 100%;
                            display: flex;
                            flex-direction: column;
                            justify-content: center;
                            align-items: center;
                            background-color: #000000;
                            padding: 20px;
                            color: white;">
                            <h1>{self.nome}</h1>
                            <h2>{self.classe}</h2>
                            <h2>Rank{self.rank}</h2>
                            <h2>Núcleos: {self.nucleos}</h2>
                            <h3>Status</h3>
                            <p style="margin: 5px 0; text-align: center;">Força: {self.força}</p>
                            <p style="margin: 5px 0; text-align: center;">Agilidade: {self.agilidade}</p>
                            <p style="margin: 5px 0; text-align: center;">Vigor: {self.vigor}</p>
                            <p style="margin: 5px 0; text-align: center;">Vontade: {self.vontade}</p>
                            <p style="margin: 5px 0; text-align: center;">Instinto: {self.instinto}</p>
                        </div>
                        """, unsafe_allow_html=True)
            def mudar_pagina(nome_pagina):
                st.session_state.pagina_atual = nome_pagina
            if st.button(f"Ver ficha completa do {self.nome}"):
                mudar_pagina(f"Ficha_{self.nome}")
                st.rerun()

players = [
    Player("Kang", "Great Hunter", 60, 40, 45, 50, 60, 1, "Divino"),

]


st.set_page_config(page_title="Emperors", page_icon="🎮")

st.title("🎴 Olá, player! Seja bem vindo ao seu sistema!")

st.write("""
Aqui estão todas as fichas dos players de The Emperors: Maximum Level Players. Aqui estará os status dos players ja conhecidos, sua habilidades, armas e dano!
""")

if "pagina_atual" not in st.session_state:
    st.session_state.pagina_atual = "Home"

def mudar_pagina(nome_pagina):
    st.session_state.pagina_atual = nome_pagina

cols = st.columns(len(players))

# O loop que faz todo o trabalho duro por você!
for i, player in enumerate(players):
    player.status(cols[i])


# Kang, Jae, Kim, Seojun, Miguel = st.columns(5)

# def mostrar_ficha(nome, imagem_path):
#     st.markdown(f"<h3 style='text-align: center;'>{nome}</h3>", unsafe_allow_html=True)
#     st.image(imagem_path, use_container_width=True)
#     if st.button(f"Ver ficha completa do {nome}"):
#         mudar_pagina(f"Ficha_{nome}")
#         st.rerun()


# with Kang:
#     mostrar_ficha("Kang", IMAGES["Kang"])

# with Jae:
#     mostrar_ficha("Jae", IMAGES["Jae"])

# with Kim:
#     mostrar_ficha("Kim", IMAGES["Kim"])

# with Seojun:
#     mostrar_ficha("Seojun", IMAGES["Seojun"])

# with Miguel:
#     mostrar_ficha("Miguel", IMAGES["Miguel"])


# #Configuração de cada ficha individual


def exibir_status(Player):
    status_box = f"""
    <div style="
        border: 2px solid #ffffff;
        border-radius: 10px;
        width: 100%;
        display: flex;
        justify-content: center;
        align-items: center;
        background-color: #0170fb;">
        <p>Status</p>
        <p></p>
    </div>
    """


    st.markdown(status_box, unsafe_allow_html=True)



if st.session_state.pagina_atual == "Ficha_Kang":
    st.title("Ficha do Kang")
    exibir_status("Kang")


    if st.button("Voltar"):
        mudar_pagina("Home")
        st.rerun()

elif st.session_state.pagina_atual == "Ficha_Jae":
    st.title("Ficha do Jae")
    if st.button("Voltar"):
        mudar_pagina("Home")
        st.rerun()

elif st.session_state.pagina_atual == "Ficha_Kim":
    st.title("Ficha do Kim")
    if st.button("Voltar"):
        mudar_pagina("Home")
        st.rerun()

elif st.session_state.pagina_atual == "Ficha_Seojun":
    st.title("Ficha do Seojun")
    if st.button("Voltar"):
        mudar_pagina("Home")
        st.rerun()

elif st.session_state.pagina_atual == "Ficha_Miguel":
    st.title("Ficha do Miguel")
    if st.button("Voltar"):
        mudar_pagina("Home")
        st.rerun()






# # Interação: Um campo de texto e um slider
# nome = st.text_input("Qual o nome do seu novo projeto?")
# nivel_empolgacao = st.slider("Qual seu nível de empolgação?", 0, 100, 50)

# # Botão com lógica
# if st.button("Gerar Relatório"):
#     st.success(f"Projeto '{nome}' registrado com {nivel_empolgacao}% de entusiasmo!")
#     st.balloons() # Sim, eu adoro esse efeito de festa!