"""Bot de Telegram con long polling. Por ahora solo hace eco (paso 1: comprobar el canal)."""
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

from src.config import load_settings

settings = load_settings(require_secrets=False)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Hola. Soy el agente de Infraestructura de TI: responsabilidad compartida, "
        "SLA compuesto e IAM. (Versión inicial: aún en construcción.)"
    )


async def mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.chat.send_action(ChatAction.TYPING)
    # TODO (pasos siguientes): aquí se llamará a agent.decidir(...)
    await update.message.reply_text(f"Recibí: {update.message.text}")


def main() -> None:
    if not settings.telegram_token:
        raise SystemExit("Define TELEGRAM_BOT_TOKEN en .env")
    app = Application.builder().token(settings.telegram_token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, mensaje))
    app.run_polling()


if __name__ == "__main__":
    main()
