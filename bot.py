from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

TOKEN = "METE_TOKEN_BOT_OU_ISIT"

async def start(update: Update, context):
    keyboard = [
        [InlineKeyboardButton("📊 Analyser le marché", callback_data="analyse")],
        [InlineKeyboardButton("💱 Paires disponibles", callback_data="paires")],
        [InlineKeyboardButton("ℹ️ À propos", callback_data="apropos")]
    ]

    await update.message.reply_text(
        "Bienvenue sur Market Scanner !\n\nChoisissez une option :",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context):
    query = update.callback_query
    await query.answer()

    if query.data == "analyse":
        await query.edit_message_text(
            "📊 ANALYSE DÉMO\n\n"
            "EUR/USD : En attente de données réelles.\n"
            "Aucune recommandation de trade."
        )
    elif query.data == "paires":
        await query.edit_message_text(
            "💱 PAIRES\nEUR/USD\nGBP/USD\nUSD/JPY"
        )
    elif query.data == "apropos":
        await query.edit_message_text(
            "Market Scanner est un outil éducatif gratuit."
        )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))
app.run_polling()
