"""
Configuration module for the Telegram bot.
Loads environment variables and provides configuration settings.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Bot configuration class"""

    # Required: Telegram Bot Token
    BOT_TOKEN = os.getenv('BOT_TOKEN')

    # Optional: Logging configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

    # Optional: Database URL
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///bot.db')

    # Optional: Admin user IDs
    ADMIN_IDS = [
        int(user_id.strip())
        for user_id in os.getenv('ADMIN_IDS', '').split(',')
        if user_id.strip()
    ]

    @classmethod
    def validate(cls):
        """Validate required configuration"""
        if not cls.BOT_TOKEN:
            raise ValueError(
                "BOT_TOKEN is not set. Please create a .env file "
                "with your bot token from @BotFather"
            )
        return True
