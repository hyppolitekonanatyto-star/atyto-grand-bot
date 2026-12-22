​import os
import random
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
Application,
CallbackQueryHandler,
CommandHandler,
ContextTypes,
)
​TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "VOTRE_TOKEN_ICI")
​SOLDE_INITIAL = 1000
soldes = {}
​MATCHS_FIFA = [
{"id": "fifa_1", "equipe_a": "Real Madrid", "equipe_b": "Barcelona", "cote_a": 1.9, "cote_n": 3.4, "cote_b": 2.2},
{"id": "fifa_2", "equipe_a": "PSG", "equipe_b": "Manchester City", "cote_a": 2.3, "cote_n": 3.3, "cote_b": 1.8},
{"id": "fifa_3", "equipe_a": "Liverpool", "equipe_b": "Bayern Munich", "cote_a": 2.1, "cote_n": 3.2, "cote_b": 2.0},
]
​def get_solde(user_id):
if user_id not in soldes:
soldes[user_id] = SOLDE_INITIAL
return soldes[user_id]
​def set_solde(user_id, montant):
soldes[user_id] = max(0, int(montant))
​def menu_principal():
clavier = [
[InlineKeyboardButton("FIFA Sport", callback_data="menu_fifa")],
[InlineKeyboardButton("Jeu Crash", callback_data="menu_crash")],
[InlineKeyboardButton("Mon Solde", callback_data="voir_solde")],
]
return InlineKeyboardMarkup(clavier)
​async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
user_id = update.effective_user.id
solde = get_solde(user_id)
texte = (
f"Bienvenue sur le bot FIFA et Crash.\n"
f"Votre solde virtuel est de {solde} credits.\n"
f"Choisissez une option ci-dessous :"
)
await update.message.reply_text(texte, reply_markup=menu_principal())
​async def commande_solde(update: Update, context: ContextTypes.DEFAULT_TYPE):
solde = get_solde(update.effective_user.id)
await update.message.reply_text(f"Votre solde actuel : {solde} credits.")
​async def commande_recharger(update: Update, context: ContextTypes.DEFAULT_TYPE):
user_id = update.effective_user.id
set_solde(user_id, get_solde(user_id) + 500)
await update.message.reply_text(
f"Rechargement effectue. Nouveau solde : {get_solde(user_id)} credits."
)
​async def commande_crash(update: Update, context: ContextTypes.DEFAULT_TYPE):
user_id = update.effective_user.id
if len(context.args) != 2:
await update.message.reply_text(
"Utilisation : /crash <mise> <multiplicateur>\n"
"Exemple : /crash 100 2.0"
)
return
​async def gestion_boutons(update: Update, context: ContextTypes.DEFAULT_TYPE):
query = update.callback_query
await query.answer()
data = query.data
user_id = query.from_user.id
​def main():
if TOKEN == "VOTRE_TOKEN_ICI":
raise ValueError("Definissez la variable TELEGRAM_BOT_TOKEN avec votre vrai token.")
​if name == "main":
main()
