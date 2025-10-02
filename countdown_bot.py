import asyncio
import logging
import os
from datetime import datetime, timedelta, time
from typing import Optional

import pytz
from dotenv import load_dotenv
from telegram import Bot
from telegram.error import TelegramError

# Load environment variables from .env file
load_dotenv()


class CountdownBot:
    def __init__(self, bot_token: str, target_date: str, chat_id: Optional[str] = None):
        """
        Initialize the countdown bot.
        
        Args:
            bot_token: Telegram bot token
            target_date: Target date in YYYY-MM-DD format
            chat_id: Optional chat ID to send messages to (can be set later)
        """
        self.bot = Bot(token=bot_token)
        self.target_date = datetime.strptime(target_date, "%Y-%m-%d")
        self.chat_id = chat_id
        self.logger = self._setup_logging()
        
    def _setup_logging(self) -> logging.Logger:
        """Set up logging configuration."""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('countdown_bot.log'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)
    
    def calculate_countdown(self) -> dict:
        """
        Calculate the time remaining until the target date.
        
        Returns:
            Dictionary with days, hours, minutes, and seconds remaining
        """
        now = datetime.now()
        time_diff = self.target_date - now
        
        if time_diff.total_seconds() <= 0:
            return {
                'days': 0,
                'hours': 0,
                'minutes': 0,
                'seconds': 0,
                'message': "🎉 The countdown is over! The target date has arrived!"
            }
        
        days = time_diff.days
        hours, remainder = divmod(time_diff.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        return {
            'days': days,
            'hours': hours,
            'minutes': minutes,
            'seconds': seconds,
            'message': f"⏰ Countdown: {days} days, {hours} hours, {minutes} minutes, {seconds} seconds remaining!"
        }
    
    async def send_countdown_message(self, chat_id: str) -> bool:
        """
        Send the countdown message to the specified chat.
        
        Args:
            chat_id: Telegram chat ID to send message to
            
        Returns:
            True if message sent successfully, False otherwise
        """
        try:
            countdown = self.calculate_countdown()
            message = countdown['message']
            
            await self.bot.send_message(chat_id=chat_id, text=message)
            self.logger.info(f"Countdown message sent to chat {chat_id}")
            return True
            
        except TelegramError as e:
            self.logger.error(f"Failed to send message to chat {chat_id}: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error sending message: {e}")
            return False
    
    async def schedule_daily_messages(self, chat_id: str, timezone: str = "UTC"):
        """
        Schedule daily countdown messages at midnight.
        
        Args:
            chat_id: Telegram chat ID to send messages to
            timezone: Timezone for midnight scheduling (default: UTC)
        """
        tz = pytz.timezone(timezone)
        
        while True:
            try:
                # Calculate next midnight in the specified timezone
                now = datetime.now(tz)
                tomorrow = now.date() + timedelta(days=1)
                midnight = tz.localize(datetime.combine(tomorrow, time(0, 0)))
                
                # Calculate seconds until midnight
                seconds_until_midnight = (midnight - now).total_seconds()
                
                self.logger.info(f"Next countdown message scheduled for {midnight}")
                self.logger.info(f"Sleeping for {seconds_until_midnight} seconds")
                
                # Sleep until midnight
                await asyncio.sleep(seconds_until_midnight)
                
                # Send the countdown message
                await self.send_countdown_message(chat_id)
                
            except Exception as e:
                self.logger.error(f"Error in scheduling loop: {e}")
                # Wait 1 hour before retrying
                await asyncio.sleep(3600)
    
    async def start_bot(self, chat_id: str, timezone: str = "UTC"):
        """
        Start the bot and begin sending daily countdown messages.
        
        Args:
            chat_id: Telegram chat ID to send messages to
            timezone: Timezone for midnight scheduling
        """
        self.logger.info(f"Starting countdown bot for target date: {self.target_date.date()}")
        self.logger.info(f"Chat ID: {chat_id}")
        self.logger.info(f"Timezone: {timezone}")
        
        # Send initial countdown message
        await self.send_countdown_message(chat_id)
        
        # Start the scheduling loop
        await self.schedule_daily_messages(chat_id, timezone)


async def main():
    """Main function to run the bot."""
    # Configuration - Load from environment variables or .env file
    BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    TARGET_DATE = os.getenv("TARGET_DATE", "2025-12-15")
    CHAT_ID = os.getenv("CHAT_ID")
    TIMEZONE = os.getenv("TIMEZONE", "UTC")
    
    if not BOT_TOKEN:
        print("❌ Please set your TELEGRAM_BOT_TOKEN environment variable")
        print("   You can get a bot token from @BotFather on Telegram")
        print("   Or add it to your .env file")
        return
    
    if not CHAT_ID:
        print("❌ Please set your CHAT_ID environment variable")
        print("   You can get your chat ID by adding @userinfobot to your group")
        print("   Or add it to your .env file")
        return
    
    # Create and start the bot
    bot = CountdownBot(BOT_TOKEN, TARGET_DATE)
    await bot.start_bot(CHAT_ID, TIMEZONE)


if __name__ == "__main__":
    asyncio.run(main())
