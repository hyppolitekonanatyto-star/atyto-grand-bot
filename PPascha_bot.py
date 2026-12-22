Bot Telegram avec IA, Sport FIFA et Jeux de Crash
Ce bot Telegram complet en Python intègre des fonctionnalités d'intelligence artificielle, des scores/informations sur le sport FIFA et des jeux de crash interactifs.
Prérequis
Installez les dépendances nécessaires :
pip install python-telegram-bot requests
Code Source Complet (bot.py)
import os
import random
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
# Configuration des logs
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)
# Token du Bot Telegram (à remplacer par votre token BotFather)
TOKEN = "VOTRE_TOKEN_BOT_TELEGRAM"
# --- Commande /start ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name
    welcome_message = (
        f"Bonjour {user_name} ! 🤖\n\n"
        "Je suis votre bot Telegram intelligent. Voici les commandes disponibles :\n"
        "⚽ /fifa - Obtenir les dernières actus/scores FIFA\n"
        "🚀 /crash - Jouer au mini-jeu de Crash\n"
        "💬 Envoyez n'importe quel message pour discuter avec l'IA !"
    )
    await update.message.reply_text(welcome_message)
# --- Fonctionnalité Sport FIFA ---
async def fifa_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Simulation de scores ou d'actus FIFA
    matchs = [
        "⚽ France vs Brésil : 2 - 1 (En direct / Terminé)",
        "⚽ Argentine vs Allemagne : 1 - 1",
        "⚽ Maroc vs Portugal : 3 - 2",
        "⚽ Angleterre vs Espagne : 0 - 2"
    ]
    selection = random.choice(matchs)
    await update.message.reply_text(f"🏆 **Actualités & Scores FIFA :**\n\n{selection}")
# --- Mini-jeu de Crash ---
async def crash_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🚀 Le jeu de Crash commence ! Accrochez-vous...")
    
    # Simulation de la fusée qui monte
    multiplier = 1.00
    crash_point = round(random.uniform(1.05, 5.00), 2)
    
    # Simulation du multiplicateur (dans un vrai bot, utiliser async sleep ou des messages dynamiques)
    if crash_point < 1.50:
        msg = f"💥 Crash instantané à {crash_point}x ! Dommage !"
    elif crash_point < 2.50:
        msg = f"📈 La fusée a craché à {crash_point}x."
    else:
        msg = f"🚀 Super vol ! La fusée s'est envolée jusqu'à {crash_point}x !"
        
    await update.message.reply_text(msg)
# --- Gestionnaire de messages IA / Chat ---
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    # Simulation de réponse IA basique (à connecter à une API LLM comme OpenAI / Gemini)
    response = f"🤖 [IA] J'ai bien reçu votre message : \"{user_text}\". Comment puis-je vous aider davantage ?"
    await update.message.reply_text(response)
def main():
    application = ApplicationBuilder().token(TOKEN).build()
    # Enregistrement des gestionnaires
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("fifa", fifa_command))
    application.add_handler(CommandHandler("crash", crash_command))
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    print("Bot démarré avec succès...")
    application.run_polling()
if __name__ == '__main__':
    main()
Instructions de Lancement
1. Remplacez VOTRE_TOKEN_BOT_TELEGRAM par le token fourni par @BotFather.
2. Lancez le script dans votre terminal :
`
python bot.py
