import os
import logging
import random

from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Update,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# CONFIGURATION
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# SOLDES FICTIFS
SOLDES = {}
SOLDE_INITIAL = 1000

# MATCHS DE DEMONSTRATION
MATCHS_FIFA = [
    {
        "equipe_a": "Real Madrid",
        "equipe_b": "Barcelona",
        "cote_a": 1.90,
        "cote_n": 3.20,
        "cote_b": 2.10,
    },
    {
        "equipe_a": "PSG",
        "equipe_b": "Manchester City",
        "cote_a": 2.30,
        "cote_n": 3.10,
        "cote_b": 2.00,
    },
    {
        "equipe_a": "Liverpool",
        "equipe_b": "Bayern Munich",
        "cote_a": 2.00,
        "cote_n": 3.40,
        "cote_b": 2.20,
    },
]


def get_solde(user_id):
    if user_id not in SOLDES:
        SOLDES[user_id] = SOLDE_INITIAL
    return SOLDES[user_id]


# MENU PRINCIPAL
def menu_principal():
    clavier = [
        [InlineKeyboardButton("⚽ FIFA SPORT", callback_data="fifa")],
        [InlineKeyboardButton("🔮 PRONOSTICS", callback_data="pronostics")],
        [InlineKeyboardButton("🏆 MATCHS", callback_data="matchs")],
        [InlineKeyboardButton("🎮 JEU CRASH", callback_data="crash")],
        [InlineKeyboardButton("💰 MON SOLDE", callback_data="solde")],
    ]
    return InlineKeyboardMarkup(clavier)


# BOUTON RETOUR
def bouton_retour():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔙 Retour au menu", callback_data="accueil")]
    ])


# COMMANDE START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "🔥 BIENVENUE SUR ATYTO GRAND BOT 🔥\n\n"
        "Ton assistant sportif est prêt !\n\n"
        "Choisis une option dans le menu ci-dessous."
    )

    await update.message.reply_text(
        message,
        reply_markup=menu_principal()
    )


# AFFICHER LES MATCHS
async def afficher_matchs(query):
    texte = "🏆 MATCHS DE DEMONSTRATION\n\n"

    for match in MATCHS_FIFA:
        texte += (
            f"⚽ {match['equipe_a']} - {match['equipe_b']}\n"
            f"1 : {match['cote_a']}\n"
            f"N : {match['cote_n']}\n"
            f"2 : {match['cote_b']}\n\n"
        )

    texte += "Ces données sont des exemples, pas des cotes en direct."

    await query.edit_message_text(
        texte,
        reply_markup=bouton_retour()
    )


# PRONOSTICS
async def afficher_pronostics(query):
    texte = (
        "🔮 PRONOSTICS SPORTIFS\n\n"
        "⚽ Real Madrid - Barcelona\n"
        "Pronostic de démonstration : victoire Real Madrid.\n\n"
        "⚽ PSG - Manchester City\n"
        "Pronostic de démonstration : match serré.\n\n"
        "⚽ Liverpool - Bayern Munich\n"
        "Pronostic de démonstration : les deux équipes peuvent marquer.\n\n"
        "⚠️ Ce sont des exemples, pas des prédictions garanties."
    )

    await query.edit_message_text(
        texte,
        reply_markup=bouton_retour()
    )


# JEU CRASH DE DEMONSTRATION
async def afficher_crash(query):
    clavier = [
        [InlineKeyboardButton("🎮 Jouer une partie", callback_data="jouer_crash")],
        [InlineKeyboardButton("🔙 Retour", callback_data="accueil")],
    ]

    await query.edit_message_text(
        "🎮 JEU CRASH\n\n"
        "Bienvenue dans le jeu de démonstration !\n\n"
        "Chaque partie utilise des points fictifs.\n"
        "Aucun argent réel n'est engagé.",
        reply_markup=InlineKeyboardMarkup(clavier)
    )


async def jouer_crash(query, user_id):
    solde = get_solde(user_id)
    mise = 100

    if solde < mise:
        await query.edit_message_text(
            "❌ Solde insuffisant pour jouer.",
            reply_markup=bouton_retour()
        )
        return

    multiplicateur = random.choice([0, 1.5, 2, 3])
