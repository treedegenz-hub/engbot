"""
Message formatting utilities for bot template.

Provides consistent message formatting across all bot responses.
"""

from typing import Dict, List, Optional
from config import Config


def format_welcome_message() -> str:
    """
    Format welcome message for /start command.

    Returns:
        Formatted welcome message
    """
    return (
        f"👋 Добро пожаловать в {Config.BRAND_NAME}!\n\n"
        "Я AI-помощник. "
        "Помогу вам узнать о наших курсах, преподавателях, ценах "
        "и записаться на пробное занятие.\n\n"
        "Выберите интересующий раздел в меню ниже или задайте вопрос в чате 👇"
    )


def format_help_message() -> str:
    """
    Format help message with all available commands.

    Returns:
        Formatted help message
    """
    commands = [
        ("/start", "Начать работу с ботом"),
        ("/help", "Показать список всех команд"),
        ("/menu", "Открыть главное меню"),
        ("/courses", "Каталог курсов"),
        ("/prices", "Цены и акции"),
        ("/teachers", "Наши преподаватели"),
        ("/faq", "Часто задаваемые вопросы"),
        ("/book", "Записаться на пробное занятие"),
        ("/reviews", "Отзывы студентов"),
        ("/contact", "Контактная информация"),
        ("/reset", "Очистить историю разговора"),
    ]

    message = "📋 <b>Доступные команды:</b>\n\n"
    for cmd, description in commands:
        message += f"{cmd} - {description}\n"

    message += "\n💬 Вы также можете задать любой вопрос в чате!"

    return message


def format_course_info(course_data: str) -> str:
    """
    Format course information message.

    Args:
        course_data: Raw course data from knowledge base

    Returns:
        Formatted course info
    """
    # Simple formatting for now - can be enhanced later
    return f"📚 <b>Информация о курсе</b>\n\n{course_data}"


def format_teacher_bio(teacher_data: str) -> str:
    """
    Format teacher biography.

    Args:
        teacher_data: Raw teacher data from knowledge base

    Returns:
        Formatted teacher bio
    """
    return f"👨‍🏫 <b>Наши преподаватели</b>\n\n{teacher_data}"


def format_price_table(price_data: str) -> str:
    """
    Format pricing information.

    Args:
        price_data: Raw price data from knowledge base

    Returns:
        Formatted price table
    """
    return f"💰 <b>Цены и тарифы</b>\n\n{price_data}"


def format_testimonial(testimonial_data: str) -> str:
    """
    Format student testimonial.

    Args:
        testimonial_data: Raw testimonial data from knowledge base

    Returns:
        Formatted testimonial
    """
    return f"⭐ <b>Отзывы студентов</b>\n\n{testimonial_data}"


def format_contact_info() -> str:
    """
    Format contact information message.

    Returns:
        Formatted contact info
    """
    lines = ["📞 <b>Контактная информация</b>\n"]
    if Config.CONTACT_WEBSITE:
        lines.append(f"🌐 Сайт: {Config.CONTACT_WEBSITE}")
    if Config.CONTACT_EMAIL:
        lines.append(f"📧 Email: {Config.CONTACT_EMAIL}")
    if Config.CONTACT_PHONE:
        lines.append(f"📱 Телефон: {Config.CONTACT_PHONE}")
    if Config.CONTACT_HOURS:
        lines.append(f"\n⏰ <b>Часы работы поддержки:</b>\n{Config.CONTACT_HOURS}")
    lines.append("\n💬 Telegram-бот работает 24/7")
    return "\n".join(lines)


def format_booking_confirmation(
    name: str, course: str, time: str, email: str, phone: Optional[str] = None
) -> str:
    """
    Format booking confirmation message.

    Args:
        name: Student name
        course: Selected course
        time: Selected time slot
        email: Student email
        phone: Student phone (optional)

    Returns:
        Formatted confirmation message
    """
    message = (
        "✅ <b>Запись на пробное занятие подтверждена!</b>\n\n"
        f"👤 Имя: {name}\n"
        f"📚 Курс: {course}\n"
        f"⏰ Время: {time}\n"
        f"📧 Email: {email}\n"
    )

    if phone:
        message += f"📱 Телефон: {phone}\n"

    message += (
        "\n📩 На ваш email отправлено письмо с подтверждением и ссылкой на Zoom.\n\n"
        "До встречи на занятии! 🎉"
    )

    return message


def format_error_message(error_type: str = "general") -> str:
    """
    Format user-friendly error message.

    Args:
        error_type: Type of error (general, api, timeout, validation)

    Returns:
        Formatted error message
    """
    messages = {
        "general": "😔 Произошла ошибка. Пожалуйста, попробуйте позже или обратитесь в поддержку.",
        "api": "🤖 AI-помощник временно недоступен. Попробуйте через несколько минут.",
        "timeout": "⏱️ Превышено время ожидания. Пожалуйста, попробуйте снова.",
        "validation": "⚠️ Проверьте правильность введённых данных.",
    }

    return messages.get(error_type, messages["general"])


def format_faq_category(category: str, questions: List[str]) -> str:
    """
    Format FAQ category with questions.

    Args:
        category: Category name
        questions: List of questions in the category

    Returns:
        Formatted FAQ section
    """
    message = f"❓ <b>{category}</b>\n\n"

    for i, question in enumerate(questions, 1):
        message += f"{i}. {question}\n"

    return message


def split_long_message(text: str, max_length: int = 4096) -> List[str]:
    """
    Split long message into multiple parts respecting Telegram's limit.

    Args:
        text: Message text to split
        max_length: Maximum length per message (default: Telegram's 4096)

    Returns:
        List of message parts
    """
    if len(text) <= max_length:
        return [text]

    parts = []
    current_part = ""

    # Split by paragraphs first
    paragraphs = text.split("\n\n")

    for paragraph in paragraphs:
        if len(current_part) + len(paragraph) + 2 <= max_length:
            current_part += paragraph + "\n\n"
        else:
            if current_part:
                parts.append(current_part.strip())
            current_part = paragraph + "\n\n"

    if current_part:
        parts.append(current_part.strip())

    return parts


def format_schedule_info() -> str:
    """
    Format schedule information message.

    Returns:
        Formatted schedule info
    """
    return (
        "📅 <b>Расписание занятий</b>\n\n"
        "<b>Групповые занятия:</b>\n"
        f"🌅 Утро: 08:00 – 09:00 {Config.TIMEZONE_LABEL}\n"
        f"☀️ День: 13:00 – 14:00 {Config.TIMEZONE_LABEL}\n"
        f"🌙 Вечер: 19:00 – 20:00 {Config.TIMEZONE_LABEL}\n"
        f"🌃 Поздний вечер: 20:30 – 21:30 {Config.TIMEZONE_LABEL}\n\n"
        "<b>Speaking Clubs:</b>\n"
        f"Суббота: 11:00 и 18:00 {Config.TIMEZONE_LABEL}\n\n"
        f"📍 Все занятия проходят в {Config.BOOKING_PLATFORM}\n"
        "⏰ Расписание подбирается с учётом вашего часового пояса"
    )
