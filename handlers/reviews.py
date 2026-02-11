"""Reviews command handler."""

from telegram import Update
from telegram.ext import ContextTypes

from content import REVIEWS_TEXT
from utils.keyboards import get_reviews_keyboard
from utils.logger import setup_logger, log_command

logger = setup_logger("handlers.reviews")


async def reviews_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    log_command(logger, user_id, "/reviews")

    msg = await update.message.reply_text(
        REVIEWS_TEXT, reply_markup=get_reviews_keyboard(), parse_mode="HTML"
    )
    context.user_data["menu_message_id"] = msg.message_id
