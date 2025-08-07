import streamlit as st
import random

def generer_compliment(nom):
    compliments = [
        "Tu es incroyable !",
        "Tu vas accomplir de grandes choses.",
        "Ton énergie est contagieuse.",
        "Tu es une personne brillante.",
        "Tu fais une vraie différence.",
        "Ton sourire peut illuminer une pièce."
    ]
    compliment = random.choice(compliments)
    return f"{nom}, {compliment}"

# Interface Streamlit
st.title("🪄 Générateur de Compliments")
nom = st.text_input("Entre ton prénom")

if st.button("Obtenir un compliment"):
    message = generer_compliment(nom)
    st.success(message)
