#importation des package

import customtkinter as ctk #Crée l'interface graphique moderne
from datetime import datetime #Gère les dates et heures
import pytz #Gère les fuseaux horaires mondiaux

#  Dictionnaire des pays africains
pays_africains = {
    "algérie": {
        "capitale": "Alger",
        "population": "44 millions",
        "langue": "Arabe, Berbère",
        "monnaie": "Dinar algérien (DZD)",
        "fuseau": "Africa/Algiers"
    },
    "maroc": {
        "capitale": "Rabat",
        "population": "37 millions",
        "langue": "Arabe, Berbère",
        "monnaie": "Dirham marocain (MAD)",
        "fuseau": "Africa/Casablanca"
    },
    "tunisie": {
        "capitale": "Tunis",
        "population": "12 millions",
        "langue": "Arabe",
        "monnaie": "Dinar tunisien (TND)",
        "fuseau": "Africa/Tunis"
    },
    "égypte": {
        "capitale": "Le Caire",
        "population": "104 millions",
        "langue": "Arabe",
        "monnaie": "Livre égyptienne (EGP)",
        "fuseau": "Africa/Cairo"
    },
    "nigeria": {
        "capitale": "Abuja",
        "population": "218 millions",
        "langue": "Anglais",
        "monnaie": "Naira (NGN)",
        "fuseau": "Africa/Lagos"
    },
    "afrique du sud": {
        "capitale": "Pretoria, Le Cap, Bloemfontein",
        "population": "60 millions",
        "langue": "11 langues officielles",
        "monnaie": "Rand (ZAR)",
        "fuseau": "Africa/Johannesburg"
    },
    "kenya": {
        "capitale": "Nairobi",
        "population": "54 millions",
        "langue": "Swahili, Anglais",
        "monnaie": "Shilling kényan (KES)",
        "fuseau": "Africa/Nairobi"
    },
    "éthiopie": {
        "capitale": "Addis-Abeba",
        "population": "120 millions",
        "langue": "Amharique",
        "monnaie": "Birr éthiopien (ETB)",
        "fuseau": "Africa/Addis_Ababa"
    },
    "ghana": {
        "capitale": "Accra",
        "population": "32 millions",
        "langue": "Anglais",
        "monnaie": "Cedi ghanéen (GHS)",
        "fuseau": "Africa/Accra"
    },
    "sénégal": {
        "capitale": "Dakar",
        "population": "17 millions",
        "langue": "Français",
        "monnaie": "Franc CFA (XOF)",
        "fuseau": "Africa/Dakar"
    },
    "côte d'ivoire": {
        "capitale": "Yamoussoukro (politique), Abidjan (économique)",
        "population": "27 millions",
        "langue": "Français",
        "monnaie": "Franc CFA (XOF)",
        "fuseau": "Africa/Abidjan"
    },
    "cameroun": {
        "capitale": "Yaoundé",
        "population": "28 millions",
        "langue": "Français, Anglais",
        "monnaie": "Franc CFA (XAF)",
        "fuseau": "Africa/Douala"
    },
    "tanzanie": {
        "capitale": "Dodoma",
        "population": "63 millions",
        "langue": "Swahili, Anglais",
        "monnaie": "Shilling tanzanien (TZS)",
        "fuseau": "Africa/Dar_es_Salaam"
    },
    "ouganda": {
        "capitale": "Kampala",
        "population": "47 millions",
        "langue": "Anglais, Swahili",
        "monnaie": "Shilling ougandais (UGX)",
        "fuseau": "Africa/Kampala"
    },
    "rwanda": {
        "capitale": "Kigali",
        "population": "13 millions",
        "langue": "Kinyarwanda, Français, Anglais",
        "monnaie": "Franc rwandais (RWF)",
        "fuseau": "Africa/Kigali"
    },
    "mali": {
        "capitale": "Bamako",
        "population": "22 millions",
        "langue": "Français",
        "monnaie": "Franc CFA (XOF)",
        "fuseau": "Africa/Bamako"
    },
    "guinée": {
        "capitale": "Conakry",
        "population": "13 millions",
        "langue": "Français",
        "monnaie": "Franc guinéen (GNF)",
        "fuseau": "Africa/Conakry"
    },
    "bénin": {
        "capitale": "Porto-Novo",
        "population": "13 millions",
        "langue": "Français",
        "monnaie": "Franc CFA (XOF)",
        "fuseau": "Africa/Porto-Novo"
    },
    "togo": {
        "capitale": "Lomé",
        "population": "8 millions",
        "langue": "Français",
        "monnaie": "Franc CFA (XOF)",
        "fuseau": "Africa/Lome"
    },
    "zimbabwe": {
        "capitale": "Harare",
        "population": "15 millions",
        "langue": "Anglais, Shona, Ndébélé",
        "monnaie": "Dollar zimbabwéen (ZWL)",
        "fuseau": "Africa/Harare"
    }
}
#Fonction principale : chat_response()
def chat_response(user_input):
    user_input_lower = user_input.lower().strip()
    # Messages de bienvenue
    if user_input_lower in ["augustin"]:
        return "Bonjour ! Oui Mr Augustin est le fondateur de ce Chat bot d'IA Vous pouvez me demander :\n- L'heure d'un pays (ex: 'heure en Guinée')"
    # Messages de bienvenue
    if user_input_lower in ["bonjour", "salut", "hello"]:
        return "Bonjour ! Je suis votre assistant pour les informations sur l'Afrique. Vous pouvez me demander :\n- L'heure d'un pays (ex: 'heure en Guinée')\n- Les informations d'un pays (ex: 'info Guinée')\n- La liste des pays disponibles (tapez 'liste')"
    #Retourne un message d'accueil avec les instructions
    if user_input_lower in ["aide", "help", "?"]:
        return "Commandes disponibles :\n- 'heure [pays]' : Affiche l'heure actuelle du pays\n- 'info [pays]' : Affiche les informations du pays\n- 'liste' : Affiche tous les pays disponibles\n- 'merci' : Pour terminer"
    #Affiche la liste de toutes les commandes possibles
    if user_input_lower == "liste":
        pays_list = "\n".join([f"- {pays.title()}" for pays in pays_africains.keys()]) # récupère tous les noms de pays,boucle sur chaque pays,met la première lettre en majuscule (algérie → Algérie),crée une ligne avec un tiret, joint toutes les lignes avec des sauts de ligne

        return f"Pays africains disponibles :\n{pays_list}"
    #Messages d'au revoir
    if user_input_lower in ["merci", "au revoir", "bye", "ok", "cool"]:
        return "Au revoir ! À bientôt sur Bot de Mr Augustin ! 🌍"
    
    # Recherche de l'heure
    if "heure" in user_input_lower:
        for pays, info in pays_africains.items():
            if pays in user_input_lower:
                #Vérifie si le nom du pays est mentionné
                try:
                    tz = pytz.timezone(info["fuseau"]) # crée l'objet fuseau horaire et #obtient l'heure actuelle dans ce fuseau
                    heure_actuelle = datetime.now(tz).strftime("%H:%M:%S") # formate l'heure (Heures:Minutes:Secondes)
                    date_actuelle = datetime.now(tz).strftime("%d/%m/%Y") #formate la date (Jour/Mois/Année)
                    return f" Il est actuellement {heure_actuelle} en {pays.title()}\n Date : {date_actuelle}"
                # gère les erreurs si le fuseau est invalide
                except:
                    return f"Désolé, impossible d'obtenir l'heure pour {pays.title()}"
        return "Veuillez préciser un pays. Exemple : 'heure maroc'"
    
    # Recherche d'informations
    #Triple guillemets """ :

#Permettent d'écrire du texte sur plusieurs lignes
#Les sauts de ligne sont conservés dans l'affichage

#Recherche directe du pays
    if "info" in user_input_lower or "information" in user_input_lower:
        for pays, info in pays_africains.items():
            if pays in user_input_lower:
                return f""" Informations sur {pays.title()} :
    Capitale : {info['capitale']}
    Population : {info['population']}
    Langue(s) : {info['langue']}
    Monnaie : {info['monnaie']}"""
        return "Veuillez préciser un pays. Exemple : 'info kenya'"
    
    # Recherche directe du pays
    for pays, info in pays_africains.items():
        if pays in user_input_lower:
            try:
                tz = pytz.timezone(info["fuseau"])
                heure_actuelle = datetime.now(tz).strftime("%H:%M:%S")
                date_actuelle = datetime.now(tz).strftime("%d/%m/%Y")
                return f""" {pays.title()}
     Capitale : {info['capitale']}
     Population : {info['population']}
     Langue(s) : {info['langue']}
     Monnaie : {info['monnaie']}
     Heure actuelle : {heure_actuelle}
     Date : {date_actuelle}"""
            except:
                return f"Informations trouvées pour {pays.title()} mais impossible d'obtenir l'heure."
    
    return "Désolé, je n'ai pas compris. Tapez 'aide' pour voir les commandes disponibles."
# Fonction d'envoi de message
def send_message(event=None): #permet d'appeler la fonction avec la touche Entrée ou le bouton
    user_message = user_input.get() #récupère le texte saisi par l'utilisateur
    if user_message.strip() != "": #Vérifie que le message n'est pas vide (ignorer les espaces)
        chat_history.configure(state="normal") #Active la modification du champ de texte (il est normalement en lecture seule)
        chat_history.insert("end", f"Vous: {user_message}\n", 'user') #insère à la fin du texte et "f"Vous: {user_message}\n"" texte à insérer avec saut de ligne, User tag pour appliquer une couleur spécifique
        bot_response = chat_response(user_message)
        #Appelle la fonction qui génère la réponse, Insère la réponse avec le tag 'bot' (couleur verte),\n\n : double saut de ligne pour espacer les messages

        chat_history.insert("end", f"Bot Afrique: {bot_response}\n\n", 'bot')
        chat_history.configure(state="disabled") #remet en lecture seule
        chat_history.see("end") # fait défiler automatiquement vers le bas
        user_input.delete(0, "end") #efface le champ de saisie

# Configuration de l'interface
app = ctk.CTk()
app.geometry("600x700")
app.title("Chatbot AUGUSTIN pour Afrique 🌍")

# En-tête
"""CTkLabel : crée un texte d'affichage
app : l'élément parent (la fenêtre)
font=("Arial", 20, "bold") : police Arial, taille 20, en gras
.pack(pady=10) : place l'élément avec 10 pixels d'espace vertical """

header = ctk.CTkLabel(app, text=" Chatbot Augustin Informations Afrique ", font=("Arial", 20, "bold"))
header.pack(pady=10)

sous_titre = ctk.CTkLabel(app, text="Découvrez l'heure et les informations des pays africains", font=("Arial", 12))
sous_titre.pack(pady=5)

# Zone d'affichage des messages
#CTkTextbox : zone de texte multiligne
#state="disabled" : en lecture seule (non modifiable par l'utilisateur)
#tag_config : configure les couleurs, user" : couleur ("green") "bot" : blanc ("white")""




chat_history = ctk.CTkTextbox(app, height=450, state="disabled", font=("Arial", 18))
chat_history.tag_config("user", foreground="green")
chat_history.tag_config("bot", foreground="white")
chat_history.pack(pady=10, padx=10, fill="both", expand=True) # Jughead/Augustin

# Message de bienvenue
"""Active temporairement la modification
Insère le message de bienvenue
Remet en lecture seule"""
chat_history.configure(state="normal")
chat_history.insert("end", "ChatBot Augustin : Bienvenue ! Tapez le nom de votre pays et vous aurez les infos\n\n", 'bot')
chat_history.configure(state="disabled")

# Champ de saisie et bouton d'envoi # Jughead/Augustin
"""CTkFrame : conteneur pour grouper plusieurs éléments
fill="x" : s'étend sur toute la largeur"""
user_input_frame = ctk.CTkFrame(app)
user_input_frame.pack(pady=10, padx=10, fill="x")

"""CTkEntry : champ de saisie (une ligne)
placeholder_text : texte gris affiché quand le champ est vide
side="left" : aligne à gauche"""

user_input = ctk.CTkEntry(user_input_frame, placeholder_text="Augustin: Tapez votre message", width=450, font=("Arial", 12))
user_input.pack(side="left", padx=5)

send_button = ctk.CTkButton(user_input_frame, text="Envoyer", command=send_message, width=100)
send_button.pack(side='left')

# Associer la touche "Entrée"
app.bind("<Return>", send_message)

app.mainloop()