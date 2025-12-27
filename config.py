import os

# Try to load dotenv, but don't fail if not available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

BOT_TOKEN = os.getenv('BOT_TOKEN')
if not BOT_TOKEN:
    # For testing - you can set token directly here
    BOT_TOKEN = "8569735456:AAFY9EorGt55JK-loTzI-qT2OPCUhSaeQB8"  # Replace with your bot token

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN not found. Please set BOT_TOKEN environment variable or add it to .env file")

# URLs
EMDR_COURSE_URL = "https://instsocium.ru/emdr"

# Bot settings
ADMIN_ID = os.getenv('ADMIN_ID')  # Optional: for admin notifications
ADMIN_CHAT_ID = os.getenv('ADMIN_CHAT_ID') or "119513044"  # Chat ID for @TatianaThuret
