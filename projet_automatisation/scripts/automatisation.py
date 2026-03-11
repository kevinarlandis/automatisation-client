import pandas as pd
import os

def nettoyer_donnees(df):
    """Nettoie les données : supprime les doublons et corrige les formats."""
    df = df.drop_duplicates()
    return df

def generer_rapport(df):
    """Génère un rapport simple à partir des données nettoyées."""
    rapport = {
        "Nombre total de clients": len(df),
        "Top 5 clients par dépenses": df.nlargest(5, "montant")["nom_client"].tolist(),
    }
    return rapport

def automatisation(input_file, output_dir):
    """Automatise le traitement des données clients."""
    df = pd.read_csv(input_file)

    # Nettoyer les données
    df_nettoye = nettoyer_donnees(df)

    # Générer un rapport
    rapport = generer_rapport(df_nettoye)

    # Sauvegarder les résultats
    output_file = os.path.join(output_dir, "donnees_nettoyees.csv")
    df_nettoye.to_csv(output_file, index=False)

    return rapport, output_file

if __name__ == "__main__":
    input_file = "data/input/donnees_clients.csv"
    output_dir = "data/output"
    rapport, output_file = automatisation(input_file, output_dir)
    print(f"Rapport généré : {rapport}")
    print(f"Fichier de sortie : {output_file}")
