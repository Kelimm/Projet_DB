import requests
import streamlit as st
from requirements_page import requirements

BASE_URL = "http://127.0.0.1:5000"

st.title("Gestion de tests fonctionnels")

st.sidebar.title("Navigation")
menu = st.sidebar.selectbox(
    "",
    [
    "Accueil",
    "Exigences",
    "Campagnes de Test",
    "Suivi des Testeurs",
    ],
)

if menu == "Accueil":
    st.header("Documentation & Rapport du Projet")

    try :
        with open("../README.md", "r", encoding="utf-8") as f:
            md = f.read()

        st.markdown(md)

    except FileNotFoundError:
        st.warning("Fichier du rapport introuvable.")

elif menu == "Exigences":
    requirements()