"""Main bot application for SpeakFlow English."""

import sys
from telegram import Update, BotCommand
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters,
)

from config import Config
from utils.logger import setup_logger

from handlers.start import start_command
from handlers.help import help_command
from handlers.menu import menu_command
from handlers.reset import reset_command
from handlers.courses import courses_command
from handlers.prices import prices_command
from handlers.teachers import teachers_command
from handlers.reviews import reviews_command
from handlers.faq import faq_command
from handlers.contact import contact_command
from handlers.booking import book_command, handle_booking_input
from handlers.conversation import handle_message
from handlers.callbacks import button_callback

from services.conversation_manager import ConversationManager

logger = setup_logger("bot.main")


async def post_init(application: Application) -> None:
    """Set bot commands for the Menu button (left of text input)."""
    commands = [
        BotCommand("start", "Запустить бота"),
        BotCommand("menu", "Главное меню"),
        BotCommand("courses", "Каталог курсов"),
        BotCommand("prices", "Цены и скидки"),
        BotCommand("teachers", "Преподаватели"),
        BotCommand("book", "Пробное занятие"),
        BotCommand("faq", "Частые вопросы"),
        BotCommand("reviews", "Отзывы студентов"),
        BotCommand("contact", "Контакты"),
        BotCommand("help", "Помощь"),
    ]
    await application.bot.set_my_commands(commands)
    logger.info("Bot commands menu set successfully")


def main() -> None:
    try:
        Config.validate()

        logger.info("=" * 50)
        logger.info("SpeakFlow English Bot Starting")
        logger.info(f"Model: {Config.OPENROUTER_MODEL}")
        logger.info(f"AI Chat: {'Enabled' if Config.ENABLE_AI_CHAT else 'Disabled'}")
        logger.info(f"Booking: {'Enabled' if Config.ENABLE_BOOKING else 'Disabled'}")
        logger.info("=" * 50)

        app = Application.builder().token(Config.TELEGRAM_BOT_TOKEN).post_init(post_init).build()

        # Command handlers
        app.add_handler(CommandHandler("start", start_command))
        app.add_handler(CommandHandler("help", help_command))
        app.add_handler(CommandHandler("menu", menu_command))
        app.add_handler(CommandHandler("reset", reset_command))
        app.add_handler(CommandHandler("courses", courses_command))
        app.add_handler(CommandHandler("prices", prices_command))
        app.add_handler(CommandHandler("teachers", teachers_command))
        app.add_handler(CommandHandler("reviews", reviews_command))
        app.add_handler(CommandHandler("faq", faq_command))
        app.add_handler(CommandHandler("contact", contact_command))

        if Config.ENABLE_BOOKING:
            app.add_handler(CommandHandler("book", book_command))

        # Callback query handler
        app.add_handler(CallbackQueryHandler(button_callback))

        # Text message handler
        async def message_router(update: Update, context) -> None:
            if ConversationManager.is_in_booking_flow(context):
                await handle_booking_input(update, context)
            elif Config.ENABLE_AI_CHAT:
                await handle_message(update, context)
            else:
                await update.message.reply_text(
                    "Используйте /menu для навигации."
                )

        app.add_handler(
            MessageHandler(
                filters.TEXT & ~filters.COMMAND & filters.ChatType.PRIVATE,
                message_router,
            )
        )

        logger.info("All handlers registered successfully")

        # Knowledge base status
        kb_files = ["company", "courses", "teachers", "testimonials", "pricing", "faq", "policies"]
        loaded = [f for f in kb_files if Config.get_knowledge_file(f"{f}.txt")]
        logger.info(f"Knowledge base: {len(loaded)}/{len(kb_files)} files")

        logger.info("Starting bot polling...")
        app.run_polling(drop_pending_updates=True)

    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
