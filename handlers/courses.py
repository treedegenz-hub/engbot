"""Courses command handler."""

from telegram import Update
from telegram.ext import ContextTypes

from content import COURSES_INTRO
from utils.keyboards import get_courses_keyboard
from utils.logger import setup_logger, log_command

logger = setup_logger("handlers.courses")


async def courses_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    log_command(logger, user_id, "/courses")

    msg = await update.message.reply_text(
        COURSES_INTRO,
        reply_markup=get_courses_keyboard(),
        parse_mode="HTML",
    )
    context.user_data["menu_message_id"] = msg.message_id
