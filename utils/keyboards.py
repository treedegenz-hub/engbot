"""Inline keyboard builders — auto-generated from content.py catalogs."""

from typing import Optional
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

from content import (
    COURSE_CATALOG, TEACHER_CATALOG, FAQ_CATALOG,
    BOOKING_COURSES, BOOKING_TIME_SLOTS,
)


def get_main_menu_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("📚 Курсы", callback_data="menu_courses"),
            InlineKeyboardButton("💰 Цены", callback_data="menu_prices"),
        ],
        [
            InlineKeyboardButton("👨‍🏫 Преподаватели", callback_data="menu_teachers"),
            InlineKeyboardButton("📅 Расписание", callback_data="menu_schedule"),
        ],
        [
            InlineKeyboardButton("⭐ Отзывы", callback_data="menu_reviews"),
            InlineKeyboardButton("❓ FAQ", callback_data="menu_faq"),
        ],
        [
            InlineKeyboardButton("🤖 Подобрать курс", callback_data="menu_recommend"),
        ],
        [
            InlineKeyboardButton("📝 Пробное занятие", callback_data="menu_book"),
            InlineKeyboardButton("📞 Контакты", callback_data="menu_contact"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


# ── Courses (auto-generated from COURSE_CATALOG) ──

def get_courses_keyboard() -> InlineKeyboardMarkup:
    keyboard = []
    row = []
    for course_id, emoji, label in COURSE_CATALOG:
        row.append(InlineKeyboardButton(f"{emoji} {label}", callback_data=course_id))
        if len(row) == 2:
            keyboard.append(row)
            row = []
    if row:
        keyboard.append(row)
    keyboard.append([InlineKeyboardButton("⬅️ Меню", callback_data="back_to_menu")])
    return InlineKeyboardMarkup(keyboard)


def get_course_detail_keyboard(course_id: str) -> InlineKeyboardMarkup:
    # Derive booking callback: "course_a1a2" -> "book_a1a2"
    book_id = "book_" + course_id.removeprefix("course_")
    keyboard = [
        [InlineKeyboardButton("📝 Записаться на пробное", callback_data=book_id)],
        [
            InlineKeyboardButton("💬 Задать вопрос", callback_data="menu_recommend"),
            InlineKeyboardButton("⬅️ Курсы", callback_data="menu_courses"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


# ── Teachers (auto-generated from TEACHER_CATALOG) ──

def get_teachers_list_keyboard() -> InlineKeyboardMarkup:
    keyboard = []
    row = []
    for teacher_id, emoji, label in TEACHER_CATALOG:
        row.append(InlineKeyboardButton(f"{emoji} {label}", callback_data=teacher_id))
        if len(row) == 2:
            keyboard.append(row)
            row = []
    if row:
        keyboard.append(row)
    keyboard.append([InlineKeyboardButton("⬅️ Меню", callback_data="back_to_menu")])
    return InlineKeyboardMarkup(keyboard)


def get_teacher_detail_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("📝 Записаться на пробное", callback_data="menu_book")],
        [InlineKeyboardButton("⬅️ Преподаватели", callback_data="menu_teachers")],
    ]
    return InlineKeyboardMarkup(keyboard)


# ── FAQ (auto-generated from FAQ_CATALOG) ──

def get_faq_categories_keyboard() -> InlineKeyboardMarkup:
    keyboard = []
    row = []
    for faq_id, emoji, label in FAQ_CATALOG:
        row.append(InlineKeyboardButton(f"{emoji} {label}", callback_data=faq_id))
        if len(row) == 2:
            keyboard.append(row)
            row = []
    if row:
        keyboard.append(row)
    keyboard.append([InlineKeyboardButton("💬 Не нашли ответ? Спросите AI", callback_data="menu_recommend")])
    keyboard.append([InlineKeyboardButton("⬅️ Меню", callback_data="back_to_menu")])
    return InlineKeyboardMarkup(keyboard)


def get_faq_answer_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("💬 Ещё вопрос? Спросите AI", callback_data="menu_recommend")],
        [InlineKeyboardButton("⬅️ FAQ", callback_data="menu_faq")],
    ]
    return InlineKeyboardMarkup(keyboard)


# ── Booking (auto-generated from BOOKING_COURSES / BOOKING_TIME_SLOTS) ──

def get_booking_courses_keyboard() -> InlineKeyboardMarkup:
    keyboard = []
    for book_id, display_name in BOOKING_COURSES.items():
        keyboard.append([InlineKeyboardButton(display_name, callback_data=book_id)])
    keyboard.append([InlineKeyboardButton("❌ Отменить", callback_data="booking_cancel")])
    return InlineKeyboardMarkup(keyboard)


def get_booking_time_keyboard() -> InlineKeyboardMarkup:
    keyboard = []
    for time_id, display_name in BOOKING_TIME_SLOTS.items():
        keyboard.append([InlineKeyboardButton(display_name, callback_data=time_id)])
    keyboard.append([InlineKeyboardButton("❌ Отменить", callback_data="booking_cancel")])
    return InlineKeyboardMarkup(keyboard)


# ── Utility keyboards ──

def get_back_to_menu_keyboard() -> InlineKeyboardMarkup:
    keyboard = [[InlineKeyboardButton("⬅️ Меню", callback_data="back_to_menu")]]
    return InlineKeyboardMarkup(keyboard)


def get_cancel_keyboard() -> InlineKeyboardMarkup:
    keyboard = [[InlineKeyboardButton("❌ Отменить", callback_data="booking_cancel")]]
    return InlineKeyboardMarkup(keyboard)


def get_confirm_keyboard(action: str = "confirm") -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("✅ Подтвердить", callback_data=f"{action}_yes"),
            InlineKeyboardButton("❌ Отменить", callback_data=f"{action}_no"),
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


def get_ai_menu_keyboard() -> InlineKeyboardMarkup:
    keyboard = [[InlineKeyboardButton("📋 Меню", callback_data="show_menu")]]
    return InlineKeyboardMarkup(keyboard)


# ── Smart AI keyboard with contextual buttons ──

_INTENT_RULES = [
    # (keywords_list, button_label, callback_data)
    (["запис", "пробн", "trial", "book", "занятие записа"], "📝 Записаться", "menu_book"),
    (["курс", "program", "обучен", "уровен", "level"], "📚 Курсы", "menu_courses"),
    (["цен", "стои", "скидк", "оплат", "рассрочк", "тариф", "price"], "💰 Цены", "menu_prices"),
    (["преподав", "учител", "teacher", "педагог"], "👨‍🏫 Преподаватели", "menu_teachers"),
    (["расписан", "график", "schedule", "время занят"], "📅 Расписание", "menu_schedule"),
    (["отзыв", "review", "мнени", "рейтинг"], "⭐ Отзывы", "menu_reviews"),
    (["ielts", "toefl", "экзамен", "подготовк"], "🎯 IELTS/TOEFL", "course_exam"),
    (["бизнес", "business", "делов", "карьер"], "💼 Business", "course_business"),
    (["speak", "разговор", "барьер", "говори"], "🗣 Speaking", "course_speaking"),
    (["it english", "разработч", "программист", "айти"], "💻 IT English", "course_it"),
]


def get_smart_ai_keyboard(
    user_text: str,
    ai_text: str,
    last_section: Optional[str] = None,
) -> InlineKeyboardMarkup:
    """Build AI response keyboard with contextual buttons based on conversation."""
    combined = (user_text + " " + ai_text).lower()

    # Detect relevant buttons (max 3)
    buttons = []
    seen_callbacks = set()

    for keywords, label, callback in _INTENT_RULES:
        if len(buttons) >= 3:
            break
        if callback in seen_callbacks:
            continue
        for kw in keywords:
            if kw in combined:
                buttons.append(InlineKeyboardButton(label, callback_data=callback))
                seen_callbacks.add(callback)
                break

    # Always suggest booking if we matched course-related intents
    course_intents = {"menu_courses", "course_exam", "course_business", "course_speaking", "course_it"}
    if seen_callbacks & course_intents and "menu_book" not in seen_callbacks and len(buttons) < 3:
        buttons.append(InlineKeyboardButton("📝 Записаться", callback_data="menu_book"))

    # Build keyboard rows
    keyboard = []
    if buttons:
        for i in range(0, len(buttons), 2):
            keyboard.append(buttons[i : i + 2])

    # Navigation row: Back + Menu
    nav_row = []
    if last_section:
        nav_row.append(InlineKeyboardButton("⬅️ Назад", callback_data="ai_back"))
    nav_row.append(InlineKeyboardButton("📋 Меню", callback_data="show_menu"))
    keyboard.append(nav_row)

    return InlineKeyboardMarkup(keyboard)


def get_prices_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("📝 Записаться на пробное", callback_data="menu_book")],
        [
            InlineKeyboardButton("💬 Вопрос о ценах", callback_data="menu_recommend"),
            InlineKeyboardButton("⬅️ Меню", callback_data="back_to_menu"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_reviews_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("📝 Записаться на пробное", callback_data="menu_book")],
        [InlineKeyboardButton("⬅️ Меню", callback_data="back_to_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_schedule_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("📝 Записаться на пробное", callback_data="menu_book")],
        [InlineKeyboardButton("⬅️ Меню", callback_data="back_to_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)
