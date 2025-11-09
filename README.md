# 🇬🇧 MicroLearn Bot  
**Telegram-бот для вивчення англійських слів** — простий, зручний і мотивуючий помічник, який допоможе прокачати свій словниковий запас щодня 💬✨

---

## 🚀 Можливості

- 🧠 Випадкові англійські слова для перекладу  
- 🎯 Вибір правильного варіанту серед кількох  
- ⭐ Нарахування балів за правильні відповіді  
- 📅 Денний ліміт (щоб не перенавантажуватись)  
- 📊 Перегляд статистики (очки, рівень, ліміт)  
- 🔄 Автоматичне скидання ліміту щодня опівночі  

---

## 🛠 Технології

- [Python 3.10+](https://www.python.org/)  
- [aiogram 3](https://docs.aiogram.dev/) — асинхронний фреймворк для Telegram-ботів  
- [APScheduler](https://apscheduler.readthedocs.io/) — для планування щоденного скидання ліміту  
- [SQLite3](https://www.sqlite.org/) — проста локальна база даних  

---

## 📦 Установка

### 1. Клонування репозиторію:
```bash
git clone https://github.com/THELAPISUA/MicroLearn-Bot
cd MicroLearn-Bot
```

### 2. Встановлення залежностей:
```bash
pip install -r requirements.txt
```

> Якщо файлу `requirements.txt` ще немає — ось мінімальний список:
> ```txt
> aiogram==3.*
> APScheduler==3.*
> ```

### 3. Створення бази даних
У директорії `./db` створіть файл `microlearn.db`  
та додайте дві таблиці:

```sql
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    points INTEGER DEFAULT 0,
    level INTEGER DEFAULT 0,
    daily_limit INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS words (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    en TEXT,
    uk TEXT
);
```

Потім додайте слова (наприклад, через SQLite Browser або Python-скрипт).

---

## ⚙️ Налаштування

1. Створи бота у [@BotFather](https://t.me/BotFather)  
2. Отримай **TOKEN**  
3. Створи змінну середовища:
   ```bash
   set TOKEN=тут_твій_токен
   ```
   або в `.env` файлі:
   ```
   TOKEN=тут_твій_токен
   ```

---

## ▶️ Запуск

```bash
python main.py
```

Після запуску бот автоматично:
- створить користувача в базі при першому `/start`
- дозволить навчатися до 5 слів на день
- щоночі обнулить ліміт

---

## 🧩 Структура проєкту

```
microlearn-bot/
│
├── main.py                 # Основна логіка бота
├── keyboards.py            # Клавіатури та варіанти відповідей
├── database_control.py     # Робота з базою даних
├── db/
│   └── microlearn.db       # SQLite база
├── requirements.txt        # Залежності (опціонально)
└── README.md               # Цей файл
```
