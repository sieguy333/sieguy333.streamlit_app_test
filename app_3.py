import streamlit as st
from streamlit_authenticator import Authenticate
from streamlit_option_menu import option_menu
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

# Nos données utilisateurs doivent respecter ce format

lesDonneesDesComptes = {

    'usernames': {
        'utilisateur': {
            'name': 'prout',
            'password': 'groprout',
            'email': 'utilisateur@gmail.com',
            'failed_login_attemps': 0,  # Sera géré automatiquement
            'logged_in': False,          # Sera géré automatiquement
            'role': 'utilisateur'
        },

        'proot': {
            'name': 'proot',
            'password': 'groprootMDP',
            'email': 'admin@gmail.com',
            'failed_login_attemps': 0,  # Sera géré automatiquement
            'logged_in': False,          # Sera géré automatiquement
            'role': 'administrateur'
        }
    }
}

authenticator = Authenticate(
    lesDonneesDesComptes,  # Les données des comptes
    "cookie name",         # Le nom du cookie, un str quelconque
    "cookie key",          # La clé du cookie, un str quelconque
    30,                    # Le nombre de jours avant que le cookie expire
)

authenticator.login()

@st.cache_data
def load_mpg_data():
    return pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/refs/heads/master/mpg.csv")

@st.cache_data
def load_planets_data():
    return pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/refs/heads/master/planets.csv")

def page_data():
    mpg = load_mpg_data()
    planetes = load_planets_data()


    st.title("Manipulation de données et création de graphiques")

    choix_dataset = st.selectbox("Quel dataset tu veux utiliser ?",
                ["Quel dataset ?", "Les voitures", "Les planètes"])

    if choix_dataset != "Quel dataset ?":

        dico_graph = {
                        "bar_chart" : st.bar_chart,
                        "scatter_chart" : st.scatter_chart,
                        "line_chart" : st.line_chart,
                        "map_chart" : st.map
                    }

        if choix_dataset == "Les voitures":
            choix_abscisse_v = st.selectbox("Choisis ton abscisse: ",
                            ["Ton abscisse", "mpg", "cylinders", "displacement", "horsepower", "weight", "acceleration", "model_year", "origin", "name"])
            choix_ordonnees_v = st.selectbox("Choisis ton ordonnee: ",
                            ["Ton ordonnee", "mpg", "cylinders", "displacement", "horsepower", "weight", "acceleration", "model_year", "origin", "name"])
            if choix_abscisse_v != "Ton abscisse" and choix_ordonnees_v != "Ton ordonnee":
                # abscisse_v = mpg[choix_abscisse_v]
                # ordonnes_v = mpg[choix_ordonnees_v]
        

                choix_graphiques_v = st.selectbox("Quel type de graphiques desires-tu ?",
                                                ["Selectionne un graphique", "bar_chart", "scatter_chart", "line_chart", "map_chart"])
                if choix_graphiques_v != "Selectionne un graphique":

                    # st.bar_chart (Sans parenthèses) : Ceci est une référence à l'objet fonction lui-même.
                    # L'objet fonction est stocké mais n'est pas exécuté immédiatement.

                    # st.bar_chart(...) (Avec parenthèses) : Ceci est un appel de fonction. L'action est exécutée immédiatement, 
                    # et l'expression prend la valeur de ce que la fonction retourne. 

                    graphique = dico_graph[choix_graphiques_v]

                    # dico_graph_p["bar_chart"] par exemple ne vaut pas un graphique, il vaut l'objet st.bar_chart.

                    graphique(mpg, x = choix_abscisse_v, y = choix_ordonnees_v)

                    st.write(f"Relation entre les colonnes {choix_abscisse_v} et {choix_ordonnees_v}")

                    matrice_v = st.checkbox("Afficher la matrice de corrélation")

                    if matrice_v == True:
                        try:
                            coeff = mpg[[choix_abscisse_v, choix_ordonnees_v]].corr()
                            fig, ax = plt.subplots()
                            sns.heatmap(coeff, annot = True, ax = ax)
                            st.pyplot(fig)
                            plt.close(fig)
                        except :
                            st.warning(f"La matrice de corrélation ne prend en compte que des colonnes numériques")

            else:
                pass

        else:
            choix_abscisse_p = st.selectbox("Choisis ton abscisse: ",
                                            ["Ton abscisse", "method", "number", "orbital_period", "mass", "distance", "year"])
            choix_ordonnees_p = st.selectbox("Choisis ton ordonnee: ",
                                            ["Ton ordonnee", "method", "number", "orbital_period", "mass", "distance", "year"])
            if choix_abscisse_p != "Ton abscisse" and choix_ordonnees_p != "Ton ordonnee":
                # abscisse_p = planetes[choix_abscisse_p]
                # ordonnes_p = planetes[choix_ordonnees_p]
            

                choix_graphiques_p = st.selectbox("Quel type de graphiques desires-tu ?",
                                                ["Selectionne un graphique", "bar_chart", "scatter_chart", "line_chart", "map_chart"])
                if choix_graphiques_p != "Selectionne un graphique":
                
                    graphique = dico_graph[choix_graphiques_p]

                    graphique(planetes, x = choix_abscisse_p, y = choix_ordonnees_p)

                    st.write(f"Relation entre les colonnes {choix_abscisse_p} et {choix_ordonnees_p}")

                    matrice_p = st.checkbox("Afficher la matrice de corrélation")

                    if matrice_p == True:

                        try:
                            coeff = planetes[[choix_abscisse_p, choix_ordonnees_p]].corr()
                            fig, ax = plt.subplots()
                            sns.heatmap(coeff, annot = True, ax = ax)
                            st.pyplot(fig)
                            plt.close(fig)
                        except :
                            st.warning("La matrice de corrélation ne prend en compte que des colonnes numériques")
                            


            else:
                pass

    else:
        pass

def accueil():
    
    with st.sidebar:
        authenticator.logout("Déconnexion")
        menu = option_menu(
        menu_title=None,
        options = ["Accueil", "Data"]
        )
          
    if menu == "Accueil":
        st.title("Bienvenue ma poule !")
        st.image("https://media.tenor.com/zqJ_oB4ZboYAAAAM/haha.gif")

    elif menu == "Data":
        page_data()
        


if st.session_state["authentication_status"]:
  accueil()
elif st.session_state["authentication_status"] is False:
    st.error("L'username ou le password est/sont incorrect")
elif st.session_state["authentication_status"] is None:
    st.warning('Les champs username et mot de passe doivent être remplis')