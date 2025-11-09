import sqlite3
import logging
import datetime

DB = './db/microlearn.db'


async def add_user(user_id: int):
    connection = sqlite3.connect(DB)
    cursor = connection.cursor()

    cursor.execute('SELECT 1 FROM users WHERE id = ?', (user_id,))
    exs = cursor.fetchone() is None

    if exs:
        cursor.execute('INSERT INTO users (id, points, level, daily_limit) VALUES (?, ?, ?, ?)', (user_id, 0, 0, 0))
        logging.log(logging.INFO, f"User {user_id} has created!")
    else:
        logging.log(logging.INFO, f"User {user_id} has not created: the user already exists!")

    connection.commit()
    connection.close()


async def set_const(user_id, const_n, value):
    connection = sqlite3.connect(DB)
    cursor = connection.cursor()

    cursor.execute(f'UPDATE users SET {const_n} = ? WHERE id = ?', (value, user_id))

    connection.commit()
    connection.close()


async def get_const(user_id, const_n):
    connection = sqlite3.connect(DB)
    cursor = connection.cursor()

    cursor.execute(f"SELECT {const_n} FROM users WHERE id = ?", (user_id,))
    res = cursor.fetchone()

    connection.commit()
    connection.close()

    return res[0]


async def add_to_const(user_id, const_n, value):
    connection = sqlite3.connect(DB)
    cursor = connection.cursor()

    cursor.execute(f"UPDATE users SET {const_n} = {const_n} + ? WHERE id = ?", (value, user_id))

    connection.commit()
    connection.close()


async def get_words(word_id):
    connection = sqlite3.connect(DB)
    cursor = connection.cursor()

    cursor.execute(f'SELECT en,uk FROM words WHERE id = ?', (word_id,))
    res = cursor.fetchone()

    connection.commit()
    connection.close()
    return res


def reset_data():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET daily_limit = 0")
    conn.commit()
    conn.close()
    logging.info(f"[{datetime.datetime.now()}] Дані скинуто!")