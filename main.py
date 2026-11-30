import os
import re
import asyncio
import logging

import requests
from bs4 import BeautifulSoup

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command, CommandStart
from aiogram.types import BotCommand

# --- НАСТРОЙКИ (берутся из переменных окружения Railway) ---
API_TOKEN = os.getenv("API_TOKEN")  # ← токен теперь тут

# Каналы тоже можно вынести в переменную окружения (через запятую),
# но можно оставить списком в коде — это не секрет.
CHANNELS_LIST = os.getenv(
    "CHANNELS_LIST",
    "nft_gifts,gift_exchange,nft_trading,star_gram,gift_bot"
).split(",")

UPGRADE_KEYWORDS = ["улучшил", "улучшение", "апгрейд", "upgrade", "upgraded", "повысил"]
GIFT_KEYWORDS = ["подарок", "подарки", "gift", "gifts", "nft", "unique", "collectible"]
USERNAME_RE = re.compile(r"@[A-Za-z0-9_]{4,32}")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0 Safari/537.36"
}

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

already_shown = set()
