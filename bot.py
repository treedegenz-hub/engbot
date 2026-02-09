import os
import logging
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

load_dotenv()

# --- Configuration ---
TELEGRAM_BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
OPENROUTER_API_KEY = os.environ["OPENROUTER_API_KEY"]
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
MAX_HISTORY = int(os.getenv("MAX_HISTORY_MESSAGES", "20"))
KNOWLEDGE_BASE_PATH = os.getenv("KNOWLEDGE_BASE_PATH", "knowledge_base.txt")
BOT_NAME = os.getenv("BOT_NAME", "Support Bot")

# --- Knowledge Base ---
def load_knowledge_base() -> str:
    kb_path = Path(KNOWLEDGE_BASE_PATH)
    if not kb_path.exists():
        logging.warning(f"Knowledge base not found at {kb_path}, using empty KB")
        return "No knowledge base configured."
    return kb_path.read_text(encoding="utf-8").strip()

KNOWLEDGE_BASE = load_knowledge_base()

# --- System Prompt ---
SYSTEM_PROMPT = (
    "You are a helpful customer support assistant. "
    "Answer questions based ONLY on the following knowledge base. "
    "If the answer is not in the knowledge base, politely say you don't have "
    "that information and suggest the customer contact support directly.\n"
    "Answer in the same language the customer writes in.\n\n"
    "=== KNOWLEDGE BASE ===\n"
    f"{KNOWLEDGE_BASE}\n"
    "=== END KNOWLEDGE BASE ==="
)

# --- OpenAI Client (pointed at OpenRouter) ---
client = OpenAI(
    base_url=OPENROUTER_BASE_URL,
    api_key=OPENROUTER_API_KEY,
)

# --- Conversation History ---
def get_history(context: ContextTypes.DEFAULT_TYPE) -> list[dict]:
    if "history" not in context.user_data:
        context.user_data["history"] = []
    return context.user_data["history"]

def add_to_history(context: ContextTypes.DEFAULT_TYPE, role: str, content: str) -> None:
    history = get_history(context)
    history.append({"role": role, "content": content})
    if len(history) > MAX_HISTORY * 2:
        context.user_data["history"] = history[-(MAX_HISTORY * 2):]

# --- LLM Call ---
def get_ai_response(conversation_history: list[dict]) -> str:
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history
    try:
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=messages,
            max_tokens=1024,
            temperature=0.7,
            extra_headers={
                "X-Title": BOT_NAME,
            },
        )
        return response.choices[0].message.content or "Sorry, I couldn't generate a response."
    except Exception as e:
        logging.error(f"OpenRouter API error: {e}")
        return "Sorry, I'm having trouble processing your request right now. Please try again later."

# --- Telegram Handlers ---
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data["history"] = []
    await update.message.reply_text(
        "Hello! I'm your customer support assistant. How can I help you today?\n\n"
        "Use /reset to start a new conversation."
    )

async def reset_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data["history"] = []
    await update.message.reply_text("Conversation cleared! How can I help you?")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_message = update.message.text
    if not user_message:
        return

    await update.message.chat.send_action("typing")

    add_to_history(context, "user", user_message)
    history = get_history(context)
    ai_response = get_ai_response(history)
    add_to_history(context, "assistant", ai_response)

    if len(ai_response) <= 4096:
        await update.message.reply_text(ai_response)
    else:
        for i in range(0, len(ai_response), 4096):
            await update.message.reply_text(ai_response[i : i + 4096])

# --- Main ---
def main() -> None:
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=logging.INFO,
    )

    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("reset", reset_command))
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND & filters.ChatType.PRIVATE,
            handle_message,
        )
    )

    logging.info(f"Bot started with model: {OPENROUTER_MODEL}")
    logging.info(f"Knowledge base loaded: {len(KNOWLEDGE_BASE)} characters")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
