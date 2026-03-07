"""Conversation handler for AI chat."""

from telegram import Update
from telegram.ext import ContextTypes

from content import AI_ERROR_TEXT
from services.ai_service import AIService
from services.conversation_manager import ConversationManager
from utils.logger import setup_logger, log_error
from utils.formatters import split_long_message
from utils.keyboards import get_smart_ai_keyboard, get_ai_menu_keyboard

logger = setup_logger("handlers.conversation")

ai_service = AIService()


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    user_message = update.message.text

    if not user_message:
        return

    # Remove keyboard from old menu message (don't delete the message)
    menu_msg_id = context.user_data.get("menu_message_id")
    if menu_msg_id:
        try:
            await context.bot.edit_message_reply_markup(
                chat_id=update.effective_chat.id,
                message_id=menu_msg_id,
                reply_markup=None,
            )
        except Exception:
            pass
        context.user_data.pop("menu_message_id", None)

    await update.message.chat.send_action("typing")

    try:
        ConversationManager.add_message(context, "user", user_message)
        history = ConversationManager.get_history(context)

        ai_response = ai_service.get_response(
            messages=history,
            user_id=user_id,
            context="general",
            use_cache=True,
        )

        ConversationManager.add_message(context, "assistant", ai_response)

        # Build smart keyboard based on conversation context
        last_section = context.user_data.get("last_section")
        keyboard = get_smart_ai_keyboard(user_message, ai_response, last_section)

        parts = split_long_message(ai_response)

        if len(parts) == 1:
            await update.message.reply_text(parts[0], reply_markup=keyboard)
        else:
            for part in parts[:-1]:
                await update.message.reply_text(part)
            await update.message.reply_text(parts[-1], reply_markup=keyboard)

        logger.info(f"AI response sent to user {user_id}")

    except Exception as e:
        log_error(logger, e, "AI conversation")
        await update.message.reply_text(
            AI_ERROR_TEXT,
            reply_markup=get_ai_menu_keyboard(),
        )
