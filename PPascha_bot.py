import os
import requests
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID")
SCORES_API_KEY = os.getenv("SCORES_API_KEY")

def recuperer_scores():
    # Remplacez l'URL par celle de votre API
    url = "https://api.exemple.com/scores"
    headers = {"Authorization": f"Bearer {SCORES_API_KEY}"}
    
    try:
        reponse = requests.get(url, headers=headers)
        reponse.raise_for_status()
        return reponse.json()
    except requests.exceptions.RequestException as e:
        print(f"Erreur API : {e}")
        return None

def envoyer_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHANNEL_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        reponse = requests.post(url, json=payload)
        reponse.raise_for_status()
        print("Message envoyé avec succès !")
    except requests.exceptions.RequestException as e:
        print(f"Erreur Telegram : {e}")

# Exemple de formatage et d'envoi
if __name__ == '__main__':
    donnees = recuperer_scores()
    if donnees:
        # Adaptez le formatage selon la structure de votre API
        texte_message = "⚽ *Derniers scores :*\n\n" + str(donnees)
        envoyer_telegram(texte_message)
application.add_handler(CommandHandler("start", start))
application.add_handler(CommandHandler("pronostic", pronostics))
application.add_handler(CommandHandler("scores", scores))
application.add_handler(CommandHandler("fifa", commande_fifa))
application.add_handler(CommandHandler("aide", aide))
application.add_handler(CallbackQueryHandler(bouton)) logger.info("ATYTO GRAND BOT démarre...")
application.run_polling(drop_pending_updates=True) if name == "main": main()
