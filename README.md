# Trippie Up Bot 🌫️

Премиум Telegram-бот в эстетике туманного поля.

## Структура

```
trippie-up-bot/
├── bot.py            # бот
├── requirements.txt  # зависимости
├── Dockerfile        # образ для деплоя
├── .env.example      # шаблон переменных окружения
└── assets/           # фото для /start
```

## Локальный запуск

1. Установи зависимости:

```bash
pip install -r requirements.txt
```

2. Создай файл `.env` рядом с `bot.py`:

```
BOT_TOKEN=твой_токен_от_BotFather
```

3. Загрузи переменную и запусти:

**Windows (PowerShell):**
```powershell
$env:BOT_TOKEN = "твой_токен"
python bot.py
```

**Linux / macOS:**
```bash
export BOT_TOKEN="твой_токен"
python bot.py
```

> ⚠️ Никогда не коммить `.env` — он в `.gitignore`. В репозиторий попадает только `.env.example`.

## Деплой на Railway

1. Зайди на [railway.app](https://railway.app) → **New Project** → **Deploy from GitHub repo** (или загрузи код напрямую).
2. Railway сам подхватит `Dockerfile` и соберёт образ (`python:3.11-slim`).
3. Открой сервис → вкладка **Settings** → **Variables**.
4. Добавь переменную:

```
BOT_TOKEN = твой_токен_от_BotFather
```

5. Нажми **Deploy**. Бот запустится и будет работать 24/7.

## Проверка

После запуска напиши боту `/start` — должно прийти фото с приветствием и меню.
