"""
Trippie Up — премиум Telegram-бот.
Эстетика туманного поля: тихо, медленно, дорого.
"""

import os
import sys
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = os.getenv("BOT_TOKEN")
PHOTO_PATH = os.path.join(os.path.dirname(__file__), "assets", "start_photo.jpg")

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s", level=logging.INFO
)

DIVIDER = "─────────────────────────"
DOTS = "· · · · · · · · · · · · · · · · · · · · ·"

# ─── Данные ────────────────────────────────────────────────

CHANNELS = [
    ("🌫️", "Основной канал", "Твой проводник в цифровой туман",
     "trippie_up_me", "4,530"),
    ("🌿", "Смена с Алисой", "Эстетика и меланхолия",
     "everlasting_summer_al", "1,330"),
    ("⛓️", "Atomic Zones", "Зоны распада и тишины",
     "AtomicZones", "1,600"),
    ("🕯️", "OverPik Home", "Дом на краю карты",
     "OverPik_Home", "974"),
    ("🖤", "Fatality CEO", "Власть без лица",
     "fatalityceo333", "748"),
    ("🗝️", "Stalker Fate", "Тропы, которых нет на картах",
     "stalker_fate", "494"),
    ("🌫️", "NieR Automata Art", "Машина помнит красоту",
     "nier_automata_artt", "265"),
    ("🌿", "Homeless Godd", "Бог без дома",
     "Homeless_Godd", "165"),
    ("⛓️", "Military Manners", "Порядок в тумане",
     "military_manners", "88"),
    ("🕯️", "Anime Real Life", "Границы миров стираются",
     "anime_real_lifee", "122"),
    ("🖤", "Chingi ZZ", "Сигналы из ниоткуда",
     "chingi_zz", "105"),
    ("🗝️", "Ты Отз", "Ответ, который ищут",
     "tu_otz", "142"),
    ("🌫️", "Trippie Up Music", "Звуки туманного поля",
     "trippie_up_music", "63"),
]

CHATS = [
    ("⛓️", "Trippie Up Chat", "Главная комната"),
    ("🕯️", "Оффлайн чат", "Когда туман становится реальным"),
    ("🖤", "Fatality Chat", "Комната без масок"),
    ("🗝️", "Подвал Алисы", "Там, где хранят секреты"),
    ("⛓️", "Atomic Chat", "Ядро системы"),
    ("🌿", "Чат | Боты", "Машины шепчутся между собой"),
    ("🌫️", "Взаимные подписки", "Обмен энергиями"),
]

BOTS = [
    ("🛒", "@razeholy_shop_bot", "Лавка редкостей"),
    ("✨", "@razeholy_stars_bot", "Звёзды по запросу"),
]


def menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🌿 Миры", callback_data="worlds"),
            InlineKeyboardButton("⛓️ Комнаты", callback_data="rooms"),
        ],
        [
            InlineKeyboardButton("🖤 Тени", callback_data="shadows"),
            InlineKeyboardButton("🕯️ Статистика", callback_data="stats"),
        ],
        [InlineKeyboardButton("💼 Реклама", callback_data="ads")],
    ])


def worlds_text() -> str:
    parts = ["<b>🌿 Миры</b>", "<i>Каждый канал — отдельная вселенная.</i>", ""]
    for emoji, name, desc, chan, count in CHANNELS:
        parts.append(
            f"{emoji} <b>{name}</b>\n"
            f"<i>{desc}</i>\n"
            f'<a href="https://t.me/{chan}">@{chan}</a> · <code>{count}</code>'
        )
        parts.append(DIVIDER)
    parts.append(f'🌫️ Всего миров: <code>13</code>')
    return "\n\n".join(parts)


def rooms_text() -> str:
    parts = ["<b>⛓️ Комнаты</b>", "<i>Места, где туман сгущается.</i>", ""]
    for emoji, name, desc in CHATS:
        parts.append(f"{emoji} <b>{name}</b>\n<i>{desc}</i>")
        parts.append(DIVIDER)
    parts.append(f'🖤 Участников во всех комнатах: <code>848</code>')
    return "\n\n".join(parts)


def shadows_text() -> str:
    parts = ["<b>🖤 Тени</b>", "<i>Они живут в тишине.</i>", ""]
    for emoji, bot, desc in BOTS:
        parts.append(
            f"{emoji} <a href=\"https://t.me/{bot.lstrip('@')}\">{bot}</a>\n"
            f"<i>{desc}</i>"
        )
        parts.append(DIVIDER)
    parts.append(
        "🗝️ <b>Личная связь</b>\n"
        "<i>Напиши тому, кто держит ключ.</i>\n"
        '<a href="https://t.me/trippie_up">@trippie_up</a>'
    )
    return "\n\n".join(parts)


def stats_text() -> str:
    return (
        "<b>🕯️ Статистика</b>\n"
        "<i>Данные с сервера. Туман не лжёт.</i>\n\n"
        f"{DOTS}\n\n"
        "Каналы\n"
        f"<code>13 миров · 10,261 подписчик</code>\n\n"
        "Комнаты\n"
        f"<code>7 комнат · 848 участников</code>\n\n"
        "Боты\n"
        f"<code>2 бота · 360+ пользователей</code>\n\n"
        f"{DOTS}\n\n"
        "<i>Обновляется, когда туман позволяет.</i>"
    )


def ads_text() -> str:
    return (
        "<b>💼 Реклама</b>\n"
        "<i>Твой голос в тумане — тихо, но его услышат.</i>\n\n"
        f"{DOTS}\n\n"
        "Цена договорная.\n"
        "Обсуждение — только лично:\n\n"
        '<a href="https://t.me/trippie_up">@trippie_up</a>'
    )


# ─── Хендлеры ──────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    caption = (
        "<b>Ты нашел это место.</b>\n\n"
        "Добро пожаловать в цифровое пространство Trippie Up.\n\n"
        "<i>Здесь тихо, но каждый проект — это отдельный мир 🌫️</i>\n\n"
        f"{DOTS}\n"
        "<i>· 10,261 душ следят за туманом ·</i>"
    )
    try:
        with open(PHOTO_PATH, "rb") as photo:
            await update.effective_chat.send_photo(
                photo=photo, caption=caption,
                parse_mode="HTML", reply_markup=menu_keyboard(),
            )
    except FileNotFoundError:
        await update.effective_message.reply_text(
            caption, parse_mode="HTML", reply_markup=menu_keyboard()
        )


async def on_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    texts = {
        "worlds": worlds_text(),
        "rooms": rooms_text(),
        "shadows": shadows_text(),
        "stats": stats_text(),
        "ads": ads_text(),
    }
    text = texts.get(query.data)
    if not text:
        return

    back = InlineKeyboardMarkup([
        [InlineKeyboardButton("🌫️ Меню", callback_data="menu")]
    ])

    if query.data == "menu":
        await query.edit_message_caption(
            caption=(
                "<b>Ты нашел это место.</b>\n\n"
                "Добро пожаловать в цифровое пространство Trippie Up.\n\n"
                "<i>Здесь тихо, но каждый проект — это отдельный мир 🌫️</i>\n\n"
                f"{DOTS}\n"
                "<i>· 10,261 душ следят за туманом ·</i>"
            ),
            parse_mode="HTML", reply_markup=menu_keyboard(),
        )
        return

    await query.message.reply_text(
        text + f"\n\n{DIVIDER}",
        parse_mode="HTML",
        disable_web_page_preview=True,
        reply_markup=back,
    )


def main() -> None:
    if not TOKEN:
        logging.error("Переменная окружения BOT_TOKEN не задана.")
        sys.exit(1)

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(on_callback))
    logging.info("Trippie Up бот вышел из тумана.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
