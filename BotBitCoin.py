import requests
from datetime import time
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8757399926:AAHAzfETgTXlDJVSUWp6HqIpMmMuQyMTZBM"

def buscar_bitcoin():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "bitcoin",
        "vs_currencies": "brl,usd",
        "include_24hr_change": "true"
    }

    resposta = requests.get(url, params=params)
    dados = resposta.json()["bitcoin"]

    preco_brl = dados["brl"]
    preco_usd = dados["usd"]
    variacao = dados["brl_24h_change"]

    return (
        "📊 Atualização Bitcoin\n\n"
        f"💰 Preço BRL: R$ {preco_brl:,.2f}\n"
        f"💵 Preço USD: $ {preco_usd:,.2f}\n"
        f"📈 Variação 24h: {variacao:.2f}%\n\n"
        "⚠️ Não é recomendação de investimento."
    )

async def envio_automatico(context: ContextTypes.DEFAULT_TYPE):
    mensagem = buscar_bitcoin()

    await context.bot.send_message(
        chat_id=context.job.chat_id,
        text=mensagem
    )
async def bitcoin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mensagem = buscar_bitcoin()
    await update.message.reply_text(mensagem)

async def envio_diario(context: ContextTypes.DEFAULT_TYPE):
    mensagem = buscar_bitcoin()
    await context.bot.send_message(
        chat_id=context.job.chat_id,
        text=mensagem
    )
async def iniciar(update: Update, context: ContextTypes.DEFAULT_TYPE):

    chat_id = update.effective_chat.id

    context.job_queue.run_repeating(
        envio_automatico,
        interval=3600,
        first=10,
        chat_id=chat_id
    )

    await update.message.reply_text(
        "✅ Bot iniciado!\n"
        "Vou enviar atualizações do Bitcoin a cada 1 hora.\n\n"
        "Use /bitcoin para atualizar manualmente."
    )

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", iniciar))
    app.add_handler(CommandHandler("agora", bitcoin))

    app.run_polling()

if __name__ == "__main__":
    main()