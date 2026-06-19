import pandas as pd
def create_report(orders):
    df = pd.DataFrame(orders)
    chiffre_affaire = df["total_price"].sum()
    nombre_commandes = len(df)
    panier_moyen = chiffre_affaire / nombre_commandes
    return {
    "CA": chiffre_affaire,
    "Commandes": nombre_commandes,
    "Panier moyen": panier_moyen
    }


