"""Help command handler."""

from telegram import Update
from telegram.ext import ContextTypes

from content import HELP_TEXT
from utils.keyboards import get_main_menu_keyboard
from utils.logger import setup_logger, log_command

logger = setup_logger("handlers.help")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    log_command(logger, user_id, "/help")

    msg = await update.message.reply_text(
        HELP_TEXT,
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML",
    )
    context.user_data["menu_message_id"] = msg.message_id
