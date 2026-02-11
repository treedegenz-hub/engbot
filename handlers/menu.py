"""Menu command handler."""

from telegram import Update
from telegram.ext import ContextTypes

from content import MENU_TEXT
from utils.keyboards import get_main_menu_keyboard
from utils.logger import setup_logger, log_command

logger = setup_logger("handlers.menu")


async def menu_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    log_command(logger, user_id, "/menu")

    old_msg_id = context.user_data.get("menu_message_id")
    if old_msg_id:
        try:
            await context.bot.delete_message(
                chat_id=update.effective_chat.id,
                message_id=old_msg_id,
            )
        except Exception:
            pass

    msg = await update.message.reply_text(
        MENU_TEXT,
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML",
    )
    context.user_data["menu_message_id"] = msg.message_id
