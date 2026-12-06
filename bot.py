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

# Защита от спама: список user_id через запятую. Пусто = открыт для всех.
ALLOWED_USER_IDS = {
    int(x) for x in os.getenv("ALLOWED_USER_IDS", "").replace(" ", "").split(",") if x
}

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s", level=logging.INFO
)

LINE = "━━━━━━━━━━━━"
DOTS = "· · · · · · · · · · · · · · · · · · · · ·"

WELCOME = (
    "<b>Ты нашел это место.</b>\n\n"
    "Добро пожаловать в цифровое пространство Trippie Up.\n\n"
    "<i>Здесь тихо, но каждый проект — это отдельный мир 🌫️</i>\n\n"
    f"{DOTS}\n"
    "<i>· 10,261 душ следят за туманом ·</i>"
)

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


# ─── Клавиатуры ────────────────────────────────────────────

def main_menu() -> InlineKeyboardMarkup:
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
        [InlineKeyboardButton("💫 Связаться", url="https://t.me/trippie_up")],
    ])


def back_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Назад", callback_data="main_menu")]
    ])


# ─── Тексты ────────────────────────────────────────────────

def worlds_text() -> str:
    parts = ["<b>🌿 Миры</b>", "<i>Каждый канал — отдельная вселенная.</i>", ""]
    for emoji, name, desc, chan, count in CHANNELS:
        parts.append(
            f"<blockquote>{emoji} <b>{name}</b>\n<i>{desc}</i></blockquote>"
            f'<a href="https://t.me/{chan}">Перейти</a> · <code>{count}</code>'
        )
    parts.append(f"{LINE}\n🌫️ Всего миров: <code>13</code>")
    return "\n\n".join(parts)


def rooms_text() -> str:
    parts = ["<b>⛓️ Комнаты</b>", "<i>Места, где туман сгущается.</i>", ""]
    for emoji, name, desc in CHATS:
        parts.append(
            f"<blockquote>{emoji} <b>{name}</b>\n<i>{desc}</i></blockquote>"
        )
    parts.append(f"{LINE}\n🖤 Участников во всех комнатах: <code>848</code>")
    return "\n\n".join(parts)


def shadows_text() -> str:
    parts = ["<b>🖤 Тени</b>", "<i>Они живут в тишине.</i>", ""]
    for emoji, bot, desc in BOTS:
        parts.append(
            f"<blockquote>{emoji} <b>{bot}</b>\n<i>{desc}</i></blockquote>"
            f'<a href="https://t.me/{bot.lstrip("@")}">Перейти</a>'
        )
    parts.append(
        "<blockquote>🗝️ <b>Личная связь</b>\n"
        "<i>Напиши тому, кто держит ключ.</i></blockquote>"
        '<a href="https://t.me/trippie_up">@trippie_up</a>'
    )
    return "\n\n".join(parts)


def stats_text() -> str:
    return (
        "<b>🕯️ Статистика</b>\n"
        "<i>Данные с сервера. Туман не лжёт.</i>\n\n"
        f"{DOTS}\n\n"
        "👤 Всего подписчиков: <code>10,261</code>\n"
        "🌫️ Каналов: <code>13</code>\n\n"
        "⛓️ Участников чатов: <code>848</code>\n"
        "🕯️ Комнат: <code>7</code>\n\n"
        "✨ Пользователей ботов: <code>360+</code>\n"
        "🖤 Ботов: <code>2</code>\n\n"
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
        '<a href="https://t.me/trippie_up">Написать владельцу</a>'
    )


# ─── Хендлеры ──────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat = update.effective_chat
    data = context.chat_data

    # убираем старые сообщения, чтобы не плодить
    for key in ("menu_msg_id", "sub_msg_id"):
        old = data.get(key)
        if old:
            try:
                await chat.delete_message(old)
            except Exception:
                pass
            data.pop(key, None)

    try:
        with open(PHOTO_PATH, "rb") as photo:
            sent = await chat.send_photo(
                photo=photo, caption=WELCOME,
                parse_mode="HTML", reply_markup=main_menu(),
            )
        data["menu_msg_id"] = sent.message_id
    except FileNotFoundError:
        sent = await update.effective_message.reply_text(
            WELCOME, parse_mode="HTML", reply_markup=main_menu()
        )
        data["menu_msg_id"] = sent.message_id


async def on_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    chat = query.message.chat
    data = context.chat_data

    # защита от спама (опционально)
    if ALLOWED_USER_IDS and query.from_user.id not in ALLOWED_USER_IDS:
        return

    # возврат в главное меню: чистим подменю, восстанавливаем приветствие
    if query.data == "main_menu":
        sub = data.get("sub_msg_id")
        if sub:
            try:
                await chat.delete_message(sub)
            except Exception:
                pass
            data.pop("sub_msg_id", None)

        menu = data.get("menu_msg_id")
        if menu and query.message.message_id != menu:
            # подменю было отдельным сообщением — редактируем его обратно в меню
            try:
                await query.edit_message_text(
                    WELCOME, parse_mode="HTML", reply_markup=main_menu()
                )
                data["menu_msg_id"] = query.message.message_id
                return
            except Exception:
                pass

        if menu:
            try:
                await chat.edit_message_caption(
                    caption=WELCOME,
                    parse_mode="HTML",
                    reply_markup=main_menu(),
                    message_id=menu,
                )
                return
            except Exception:
                pass

        sent = await chat.send_message(
            WELCOME, parse_mode="HTML", reply_markup=main_menu()
        )
        data["menu_msg_id"] = sent.message_id
        return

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

    # удаляем предыдущее подменю, отправляем новое на его месте
    sub = data.get("sub_msg_id")
    if sub:
        try:
            await chat.delete_message(sub)
        except Exception:
            pass

    sent = await chat.send_message(
        text, parse_mode="HTML", disable_web_page_preview=True,
        reply_markup=back_menu(),
    )
    data["sub_msg_id"] = sent.message_id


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
