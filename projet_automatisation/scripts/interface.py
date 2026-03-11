# scripts/interface.py
import streamlit as st
import pandas as pd
from automatisation import automatisation

st.title("Outil d'automatisation de gestion des données clients")

# Zone de dépôt de fichier
uploaded_file = st.file_uploader(
    "Importer un fichier CSV",
    type=["csv"],
    accept_multiple_files=False,
    help="Limite : 200MB par fichier"
)

if uploaded_file is not None:
    try:
        # Sauvegarder temporairement le fichier
        input_file = "data/input/temp.csv"
        with open(input_file, "wb") as f:
            f.write(uploaded_file.getbuffer())

        # Afficher un message de chargement
        with st.spinner("Traitement des données en cours..."):
            rapport, output_file = automatisation(input_file, "data/output")

        # Afficher le rapport
        st.subheader("Rapport généré")
        for key, value in rapport.items():
            st.write(f"**{key}:** {value}")

        # Afficher un aperçu des données nettoyées
        st.subheader("Aperçu des données nettoyées")
        df_nettoye = pd.read_csv(output_file)
        st.dataframe(df_nettoye.head())

        # Bouton de téléchargement
        st.subheader("Télécharger les données nettoyées")
        st.download_button(
            label="Télécharger le fichier nettoyé",
            data=open(output_file, "rb").read(),
            file_name="donnees_nettoyees.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error(f"Une erreur est survenue : {e}")

st.markdown(
    """
    <style>
    .stApp {
        background-color: #1E1E1E;
        color: white;
    }
    .stButton>button {
        background-color: #FF6600;
        color: black;
        border: 2px solid black;
    }
    .stDataFrame {
        background-color: #333333;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)
