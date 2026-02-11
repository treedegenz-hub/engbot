"""Contact command handler."""

from telegram import Update
from telegram.ext import ContextTypes

from content import CONTACT_TEXT
from utils.keyboards import get_back_to_menu_keyboard
from utils.logger import setup_logger, log_command

logger = setup_logger("handlers.contact")


async def contact_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    log_command(logger, user_id, "/contact")

    await update.message.reply_text(
        CONTACT_TEXT, reply_markup=get_back_to_menu_keyboard(), parse_mode="HTML"
    )
