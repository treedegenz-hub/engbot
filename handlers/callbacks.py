"""Callback query handler for inline keyboard buttons."""

from telegram import Update
from telegram.ext import ContextTypes

from content import (
    MENU_TEXT, COURSES_INTRO, COURSE_INFO, TEACHER_INFO, TEACHERS_INTRO,
    FAQ_INTRO, FAQ_ANSWERS, PRICES_TEXT, REVIEWS_TEXT, SCHEDULE_TEXT,
    CONTACT_TEXT, AI_INTRO_TEXT, BOOKING_START, BOOKING_TIME, BOOKING_NAME,
    BOOKING_CANCEL,
)
from services.booking_manager import BookingManager
from services.conversation_manager import ConversationManager
from utils.keyboards import (
    get_main_menu_keyboard,
    get_courses_keyboard,
    get_course_detail_keyboard,
    get_teachers_list_keyboard,
    get_teacher_detail_keyboard,
    get_faq_categories_keyboard,
    get_faq_answer_keyboard,
    get_booking_time_keyboard,
    get_back_to_menu_keyboard,
    get_prices_keyboard,
    get_reviews_keyboard,
    get_schedule_keyboard,
)
from utils.logger import setup_logger

logger = setup_logger("handlers.callbacks")

# Sections that can save last_section for "Back" button
_SECTION_SOURCES = {
    "menu_courses": "menu_courses",
    "menu_prices": "menu_prices",
    "menu_teachers": "menu_teachers",
    "menu_schedule": "menu_schedule",
    "menu_reviews": "menu_reviews",
    "menu_faq": "menu_faq",
    "menu_contact": "menu_contact",
}


def _save_last_section(context, current_data: str) -> None:
    """Track which section user came from before entering AI chat."""
    # Map source callbacks to their parent section
    section = _SECTION_SOURCES.get(current_data)
    if not section:
        # Try to infer from current context
        if current_data.startswith("course_"):
            section = "menu_courses"
        elif current_data.startswith("teacher_"):
            section = "menu_teachers"
        elif current_data.startswith("faq_"):
            section = "menu_faq"
    if section:
        context.user_data["last_section"] = section


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    data = query.data
    user_id = update.effective_user.id
    logger.info(f"User {user_id} pressed: {data}")

    try:
        # ── Navigation ──

        if data == "back_to_menu":
            context.user_data.pop("last_section", None)
            await query.edit_message_text(
                MENU_TEXT,
                reply_markup=get_main_menu_keyboard(),
                parse_mode="HTML",
            )
            context.user_data["menu_message_id"] = query.message.message_id

        elif data == "show_menu":
            context.user_data.pop("last_section", None)
            msg = await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text=MENU_TEXT,
                reply_markup=get_main_menu_keyboard(),
                parse_mode="HTML",
            )
            context.user_data["menu_message_id"] = msg.message_id
            try:
                await query.edit_message_reply_markup(reply_markup=None)
            except Exception:
                pass

        elif data == "ai_back":
            # Return to the section user came from
            last = context.user_data.get("last_section", "back_to_menu")
            context.user_data.pop("last_section", None)
            # Remove keyboard from AI message
            try:
                await query.edit_message_reply_markup(reply_markup=None)
            except Exception:
                pass
            # Re-dispatch to the saved section by sending a new message
            await _dispatch_section(last, update, context)

        # ── Courses ──

        elif data == "menu_courses":
            await query.edit_message_text(
                COURSES_INTRO,
                reply_markup=get_courses_keyboard(),
                parse_mode="HTML",
            )

        elif data in COURSE_INFO:
            await query.edit_message_text(
                COURSE_INFO[data],
                reply_markup=get_course_detail_keyboard(data),
                parse_mode="HTML",
            )

        # ── Prices ──

        elif data == "menu_prices":
            await query.edit_message_text(
                PRICES_TEXT,
                reply_markup=get_prices_keyboard(),
                parse_mode="HTML",
            )

        # ── Teachers ──

        elif data == "menu_teachers":
            await query.edit_message_text(
                TEACHERS_INTRO,
                reply_markup=get_teachers_list_keyboard(),
                parse_mode="HTML",
            )

        elif data in TEACHER_INFO:
            await query.edit_message_text(
                TEACHER_INFO[data],
                reply_markup=get_teacher_detail_keyboard(),
                parse_mode="HTML",
            )

        # ── Schedule ──

        elif data == "menu_schedule":
            await query.edit_message_text(
                SCHEDULE_TEXT,
                reply_markup=get_schedule_keyboard(),
                parse_mode="HTML",
            )

        # ── Reviews ──

        elif data == "menu_reviews":
            await query.edit_message_text(
                REVIEWS_TEXT,
                reply_markup=get_reviews_keyboard(),
                parse_mode="HTML",
            )

        # ── FAQ ──

        elif data == "menu_faq":
            await query.edit_message_text(
                FAQ_INTRO,
                reply_markup=get_faq_categories_keyboard(),
                parse_mode="HTML",
            )

        elif data in FAQ_ANSWERS:
            await query.edit_message_text(
                FAQ_ANSWERS[data],
                reply_markup=get_faq_answer_keyboard(),
                parse_mode="HTML",
            )

        # ── Contact ──

        elif data == "menu_contact":
            await query.edit_message_text(
                CONTACT_TEXT,
                reply_markup=get_back_to_menu_keyboard(),
                parse_mode="HTML",
            )

        # ── AI Recommend ──

        elif data == "menu_recommend":
            # Save where user came from so "Back" works
            _save_last_section(context, context.user_data.get("_current_section", ""))
            ConversationManager.reset_state(context)
            await query.edit_message_text(
                AI_INTRO_TEXT,
                reply_markup=get_back_to_menu_keyboard(),
                parse_mode="HTML",
            )

        # ── Booking flow ──

        elif data == "menu_book":
            BookingManager.start_booking(context)
            from utils.keyboards import get_booking_courses_keyboard
            await query.edit_message_text(
                BOOKING_START,
                reply_markup=get_booking_courses_keyboard(),
                parse_mode="HTML",
            )

        elif data.startswith("book_"):
            if not ConversationManager.is_in_booking_flow(context):
                BookingManager.start_booking(context)
            success = BookingManager.set_course(context, data)
            if success:
                await query.edit_message_text(
                    BOOKING_TIME,
                    reply_markup=get_booking_time_keyboard(),
                    parse_mode="HTML",
                )

        elif data.startswith("time_"):
            success = BookingManager.set_time(context, data)
            if success:
                await query.edit_message_text(
                    BOOKING_NAME,
                    parse_mode="HTML",
                )

        elif data == "booking_cancel":
            BookingManager.cancel_booking(context)
            await query.edit_message_text(
                BOOKING_CANCEL + "\n\n" + MENU_TEXT,
                reply_markup=get_main_menu_keyboard(),
                parse_mode="HTML",
            )

        # Track current section for "Back" from AI chat
        if data in _SECTION_SOURCES:
            context.user_data["_current_section"] = data

    except Exception as e:
        logger.error(f"Callback error for {data}: {e}")
        try:
            await query.edit_message_text(
                MENU_TEXT,
                reply_markup=get_main_menu_keyboard(),
                parse_mode="HTML",
            )
        except Exception:
            msg = await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text=MENU_TEXT,
                reply_markup=get_main_menu_keyboard(),
                parse_mode="HTML",
            )
            context.user_data["menu_message_id"] = msg.message_id


async def _dispatch_section(section: str, update: Update, context) -> None:
    """Send a new message for the given section (used by ai_back)."""
    chat_id = update.effective_chat.id
    section_map = {
        "menu_courses": (COURSES_INTRO, get_courses_keyboard()),
        "menu_prices": (PRICES_TEXT, get_prices_keyboard()),
        "menu_teachers": (TEACHERS_INTRO, get_teachers_list_keyboard()),
        "menu_schedule": (SCHEDULE_TEXT, get_schedule_keyboard()),
        "menu_reviews": (REVIEWS_TEXT, get_reviews_keyboard()),
        "menu_faq": (FAQ_INTRO, get_faq_categories_keyboard()),
        "menu_contact": (CONTACT_TEXT, get_back_to_menu_keyboard()),
    }

    if section in section_map:
        text, keyboard = section_map[section]
    else:
        text, keyboard = MENU_TEXT, get_main_menu_keyboard()

    msg = await context.bot.send_message(
        chat_id=chat_id,
        text=text,
        reply_markup=keyboard,
        parse_mode="HTML",
    )
    context.user_data["menu_message_id"] = msg.message_id
