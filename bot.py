"""
Trippie Up — премиум Telegram-бот.
Эстетика туманного поля: тихо, медленно, дорого.
"""

import os
import sys
import logging

from telegram import (
    Update,
    BotCommand,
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

# Защита от спама: user_id через запятую. Пусто = открыт для всех.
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
     "trippie_up_me", 4530),
    ("🌿", "Смена с Алисой", "Эстетика и меланхолия",
     "everlasting_summer_al", 1330),
    ("⛓️", "Atomic Zone", "Зоны распада и тишины",
     "AtomicZones", 1600),
    ("🕯️", "Оверпик", "Дом на краю карты",
     "OverPik_Home", 974),
    ("🖤", "Fatality", "Власть без лица",
     "fatalityceo333", 748),
    ("🗝️", "Судьба Зоны", "Тропы, которых нет на картах",
     "stalker_fate", 494),
    ("🌫️", "NieR Automata", "Машина помнит красоту",
     "nier_automata_artt", 265),
    ("🌿", "Homeless god", "Бог без дома",
     "Homeless_Godd", 165),
    ("⛓️", "military manners", "Порядок в тумане",
     "military_manners", 88),
    ("🕯️", "Твой Сон", "Границы миров стираются",
     "anime_real_lifee", 122),
    ("🖤", "Чингиз", "Сигналы из ниоткуда",
     "chingi_zz", 105),
    ("🗝️", "Отзывы", "Голоса тех, кто уже прошел",
     "tu_otz", 142),
    ("🌫️", "Музыка", "Звуки туманного поля",
     "trippie_up_music", 63),
]

CHATS = [
    ("⛓️", "Trippie Up Chat", "Главная комната", "trippie_up_chat", 237),
    ("🕯️", "Оффлайн чат", "Когда туман становится реальным", "overpik_chat", 256),
    ("🖤", "Fatality Chat", "Комната без масок", "fatality_chatt", 118),
    ("🗝️", "Подвал Алисы", "Там, где хранят секреты", "dvache_chat", 55),
    ("⛓️", "Atomic Chat", "Ядро системы", "AtomicZoneChat", 86),
    ("🌿", "Чат | Боты", "Машины шепчутся между собой", "chat_bot_raze", 45),
    ("🌫️", "Взаимные подписки", "Обмен энергиями", "vzaimno_piarrr", 47),
]

BOTS = [
    ("🛒", "@razeholy_shop_bot", "Лавка редкостей", "160+"),
    ("✨", "@razeholy_stars_bot", "Звёзды по запросу", "200+"),
]


def fmt(n: int) -> str:
    return f"{n:,}"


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
        [InlineKeyboardButton("⬅️ Назад", callback_data="back")]
    ])


# ─── Тексты ────────────────────────────────────────────────

def worlds_text() -> str:
    parts = ["<b>🌿 Миры</b>", "<i>Каждый канал — отдельная вселенная.</i>", ""]
    for emoji, name, desc, chan, count in CHANNELS:
        parts.append(
            f"<blockquote>{emoji} <b>{name}</b>\n<i>{desc}</i></blockquote>"
            f'<a href="https://t.me/{chan}">Перейти</a> · <code>{fmt(count)}</code>'
        )
    parts.append(f"{LINE}\n🌫️ Миров: <code>{len(CHANNELS)}</code>")
    return "\n\n".join(parts)


def rooms_text() -> str:
    parts = ["<b>⛓️ Комнаты</b>", "<i>Места, где туман сгущается.</i>", ""]
    for emoji, name, desc, chat_link, count in CHATS:
        parts.append(
            f"<blockquote>{emoji} <b>{name}</b>\n<i>{desc}</i></blockquote>"
            f'<a href="https://t.me/{chat_link}">Войти</a> · <code>{fmt(count)}</code>'
        )
    total = sum(c for *_, c in CHATS)
    parts.append(f"{LINE}\n🖤 Участников: <code>{fmt(total)}</code>")
    return "\n\n".join(parts)


def shadows_text() -> str:
    parts = ["<b>🖤 Тени</b>", "<i>Они живут в тишине.</i>", ""]
    for emoji, bot, desc, users in BOTS:
        parts.append(
            f"<blockquote>{emoji} <b>{bot}</b>\n<i>{desc}</i></blockquote>"
            f'<a href="https://t.me/{bot.lstrip("@")}">Перейти</a> · <code>{users}</code>'
        )
    parts.append(
        "<blockquote>🗝️ <b>Личная связь</b>\n"
        "<i>Напиши тому, кто держит ключ.</i></blockquote>"
        '<a href="https://t.me/trippie_up">Написать</a>'
    )
    return "\n\n".join(parts)


def stats_text() -> str:
    chats_total = sum(c for *_, c in CHATS)
    return (
        "<b>🕯️ Статистика</b>\n"
        "<i>Данные с сервера. Туман не лжёт.</i>\n\n"
        f"{DOTS}\n\n"
        "👤 Всего подписчиков: <code>10,261</code>\n"
        "🌫️ Каналов: <code>13</code>\n\n"
        f"⛓️ Участников чатов: <code>{fmt(chats_total)}</code>\n"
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


SECTIONS = {
    "worlds": worlds_text,
    "rooms": rooms_text,
    "shadows": shadows_text,
    "stats": stats_text,
    "ads": ads_text,
}


# ─── Хендлеры ──────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat = update.effective_chat
    data = context.chat_data

    # чистим старые сообщения — ничего не наслаивается
    for key in ("menu_msg_id", "sub_msg_id"):
        old = data.pop(key, None)
        if old:
            try:
                await chat.delete_message(old)
            except Exception:
                pass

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


async def menu_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await start(update, context)


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        stats_text(), parse_mode="HTML", disable_web_page_preview=True
    )


async def on_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    # защита от спама (опционально)
    if ALLOWED_USER_IDS and query.from_user.id not in ALLOWED_USER_IDS:
        return

    chat = update.effective_chat
    data = context.chat_data

    # ⬅️ Назад / Меню (принимаем и старые callback_data со старых клавиатур)
    if query.data in ("back", "menu", "main_menu"):
        sub = data.pop("sub_msg_id", None)
        logging.warning(f"[menu] chat={chat.id} sub={sub}")
        if sub:
            try:
                await chat.delete_message(sub)
            except Exception as e:
                logging.warning(f"[menu] delete failed: {e}")

        # если фото-меню по какой-то причине пропало — показываем текстовое меню
        if not data.get("menu_msg_id"):
            sent = await context.bot.send_message(
                chat.id, WELCOME, parse_mode="HTML", reply_markup=main_menu()
            )
            data["menu_msg_id"] = sent.message_id
        return

    section = SECTIONS.get(query.data)
    if not section:
        # неизвестный callback (старая клавиатура) — показываем актуальное меню
        sent = await context.bot.send_message(
            chat.id, WELCOME, parse_mode="HTML", reply_markup=main_menu()
        )
        data["menu_msg_id"] = sent.message_id
        return

    text = section()
    sub = data.get("sub_msg_id")
    logging.warning(f"[section] {query.data} chat={chat.id} sub={sub}")

    if sub:
        # обновляем существующее подменю на месте — без новых сообщений
        try:
            await query.edit_message_text(
                text, parse_mode="HTML",
                disable_web_page_preview=True, reply_markup=back_menu(),
            )
        except Exception:
            # клик пришел с фото-сообщения — правим наше подменю напрямую
            await context.bot.edit_message_text(
                chat_id=chat.id, message_id=sub, text=text,
                parse_mode="HTML", disable_web_page_preview=True,
                reply_markup=back_menu(),
            )
    else:
        sent = await context.bot.send_message(
            chat.id, text, parse_mode="HTML",
            disable_web_page_preview=True, reply_markup=back_menu(),
        )
        data["sub_msg_id"] = sent.message_id


async def post_init(application) -> None:
    # интерфейс ввода: подсказки команд под полем ввода
    await application.bot.set_my_commands([
        BotCommand("start", "🌫️ Войти в туман"),
        BotCommand("menu", "🕯️ Главное меню"),
        BotCommand("stats", "📊 Статистика"),
    ])


def main() -> None:
    if not TOKEN:
        logging.error("Переменная окружения BOT_TOKEN не задана.")
        sys.exit(1)

    app = ApplicationBuilder().token(TOKEN).post_init(post_init).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu", menu_command))
    app.add_handler(CommandHandler("stats", stats_command))
    app.add_handler(CallbackQueryHandler(on_callback))
    logging.info("Trippie Up бот вышел из тумана.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
