import os
import httpx
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Configuration de l'API Sports
API_SPORTS_BASE_URL = "https://v3.football.api-sports.io"
_api_cache = {}

async def fetch_api_sports(endpoint, params=None):
    cache_key = (endpoint, str(params))
    now = os.times().elapsed  # ou time.time()
    ttl = 300
    if cache_key in _api_cache:
        expiry, cached_data = _api_cache[cache_key]
        if now < expiry:
            return cached_data

    url = f"{API_SPORTS_BASE_URL}/{endpoint}"
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(url, headers={"x-apisports-key": "VOTRE_CLE_API"}, params=params)
        response.raise_for_status()
        data = response.json()

        if not data.get("errors"):
            _api_cache[cache_key] = (now + ttl, data)
        return data

async def fifa_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Recherche FIFA en cours...")

async def football_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Recherche football en cours...")

async def crash_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Analyse Crash en cours...")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Bot opérationnel !")

if__name__=='__main__':
    TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    if not TOKEN:
        raise ValueError("Token Telegram manquant")

    application = ApplicationBuilder().token(TOKEN).build()

    application.add_handler(CommandHandler("fifa", fifa_command))
    application.add_handler(CommandHandler("football", football_command))
    application.add_handler(CommandHandler("crash", crash_command))
    application.add_handler(CommandHandler("start", start))

    application.run_polling()    
