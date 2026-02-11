"""Prices command handler."""

from telegram import Update
from telegram.ext import ContextTypes

from content import PRICES_TEXT
from utils.keyboards import get_prices_keyboard
from utils.logger import setup_logger, log_command

logger = setup_logger("handlers.prices")


async def prices_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    log_command(logger, user_id, "/prices")

    msg = await update.message.reply_text(
        PRICES_TEXT, reply_markup=get_prices_keyboard(), parse_mode="HTML"
    )
    context.user_data["menu_message_id"] = msg.message_id
