import sqlite3
from faker import Faker
import random

DATABASE = "tasks.db"
USERS_NUM = 20
TASKS_NUM = 79

STATUSES = ["new", "in progress", "completed"]


def seed_status(cursor):
    cursor.executemany(
        "INSERT OR IGNORE INTO status (name) VALUES (?)",  # ігнорування статусу, якшо вже є
        [(status,) for status in STATUSES],
    )


def seed_users(cursor, fake):
    users = []
    for _ in range(USERS_NUM):
        users.append(
            (
                fake.name(),
                fake.unique.email(),
            )
        )

    cursor.executemany(
        "INSERT INTO users (fullname, email) VALUES (?, ?)",
        users,
    )


def seed_tasks(cursor, fake):
    cursor.execute("SELECT id FROM users")
    user_ids = [row[0] for row in cursor.fetchall()]

    cursor.execute("SELECT id FROM status")
    status_ids = [row[0] for row in cursor.fetchall()]

    tasks = []
    for _ in range(TASKS_NUM):
        tasks.append(
            (
                fake.sentence(nb_words=6),
                fake.text(max_nb_chars=200),
                random.choice(status_ids),
                random.choice(user_ids),
            )
        )

    cursor.executemany(
        """
        INSERT INTO tasks (title, description, status_id, user_id)
        VALUES (?, ?, ?, ?)
        """,
        tasks,
    )


def main():
    fake = Faker()
    fake.seed_instance(42)

    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()

        seed_status(cursor)
        seed_users(cursor, fake)
        seed_tasks(cursor, fake)

        conn.commit()

    print("DONE!")


if __name__ == "__main__":
    main()
