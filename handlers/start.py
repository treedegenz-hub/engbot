"""Start command handler."""

from telegram import Update
from telegram.ext import ContextTypes

from content import WELCOME_TEXT
from services.conversation_manager import ConversationManager
from utils.keyboards import get_main_menu_keyboard
from utils.logger import setup_logger, log_command

logger = setup_logger("handlers.start")


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    log_command(logger, user_id, "/start")

    ConversationManager.clear_history(context)
    ConversationManager.reset_state(context)

    name = update.effective_user.first_name or ""
    welcome = WELCOME_TEXT.format(name=f", {name}" if name else "")

    msg = await update.message.reply_text(
        welcome,
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML",
    )
    context.user_data["menu_message_id"] = msg.message_id
