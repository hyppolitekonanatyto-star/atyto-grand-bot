import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)

from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

# CONFIGURATION
TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger(name)


# MENU PRINCIPAL
def menu_principal():
    clavier = [
        [
            InlineKeyboardButton("⚽ Pronostics", callback_data="pronostics"),
            InlineKeyboardButton("📊 Scores", callback_data="scores")
        ],
        [
            InlineKeyboardButton("🎮 FIFA eSport", callback_data="fifa"),
        ],
        [
            InlineKeyboardButton("ℹ️ Aide", callback_data="aide")
        ]
    ]

    return InlineKeyboardMarkup(clavier)


# COMMANDE START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = (
        "🔥 BIENVENUE SUR ATYTO GRAND BOT 🔥\n\n"
        "Ton assistant sportif est disponible !\n\n"
        "⚽ Pronostics sportifs\n"
        "📊 Scores des matchs\n"
        "🎮 FIFA eSport virtuel\n\n"
        "Choisis une rubrique ci-dessous."
    )

    await update.message.reply_text(
        message,
        reply_markup=menu_principal()
    )


# PRONOSTICS
async def pronostics(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "⚽ PRONOSTICS SPORTIFS\n\n"
        "Le service de données sportives doit être connecté "
        "pour fournir les matchs et les analyses réels.\n\n"
        "Aucun score ni pronostic ne sera inventé."
    )


# SCORES
async def scores(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "📊 SCORES SPORTIFS\n\n"
        "Le service de résultats en direct sera disponible "
        "après connexion à une API sportive."
    )


# FIFA ESPORT
async def fifa(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "🎮 FIFA ESPORT VIRTUEL\n\n"
        "Le module FIFA eSport sera connecté à une source "
        "de données spécialisée.\n\n"
        "Les résultats devront être vérifiés avant toute analyse."
    )


# BOUTONS DU MENU
async def bouton(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    if query.data == "pronostics":
        texte = (
            "⚽ PRONOSTICS\n\n"
            "La connexion à l'API sportive reste à configurer."
        )

    elif query.data == "scores":
        texte = (
            "📊 SCORES\n\n"
            "La connexion aux résultats sportifs reste à configurer."
        )

    elif query.data == "fifa":
        texte = (
            "🎮 FIFA ESPORT\n\n"
            "Le service spécialisé reste à connecter."
        )

    elif query.data == "aide":
        texte = (
            "ℹ️ AIDE\n\n"
            "Utilise /start pour afficher le menu principal.\n"
            "Utilise /pronostic pour les pronostics.\n"
            "Utilise /scores pour les scores."
        )

    else:
        texte = "Commande inconnue."

    await query.edit_message_text(
        texte,
        reply_markup=menu_principal()
    )


# COMMANDE AIDE
async def aide(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "COMMANDES DU BOT\n\n"
        "/start - Menu principal\n"
        "/pronostic - Pronostics\n"
        "/scores - Scores sportifs\n"
        "/fifa - FIFA eSport\n"
        "/aide - Aide"
    )


# COMMANDE FIFA
async def commande_fifa(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await fifa(update, context)


# LANCEMENT DU BOT
def main():

    if not TOKEN:
        raise RuntimeError(
            "ERREUR : la variable BOT_TOKEN est absente sur Render."
     )
    application = Application.builder().token(TOKEN).build()
  application.add_handler(CommandHandler("start", start))
application.add_handler(CommandHandler("pronostic", pronostics))
application.add_handler(CommandHandler("scores", scores))
application.add_handler(CommandHandler("fifa", commande_fifa))
application.add_handler(CommandHandler("aide", aide))
application.add_handler(CallbackQueryHandler(bouton))
logger.info("ATYTO GRAND BOT démarre...")
application.run_polling(drop_pending_updates=True)


if__name__== "__main__": main()  
