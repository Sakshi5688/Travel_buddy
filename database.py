"""SQLite storage for saved trips and chat titles."""
import json
import sqlite3
from contextlib import closing

DB_FILE = "travelbuddy.db"


def run(query, values=()):
    with closing(sqlite3.connect(DB_FILE)) as connection:
        with connection:
            return connection.execute(query, values).fetchall()


def init_db():
    run("CREATE TABLE IF NOT EXISTS trips (id INTEGER PRIMARY KEY, title TEXT, plan TEXT)")
    run("CREATE TABLE IF NOT EXISTS chats (thread_id TEXT PRIMARY KEY, title TEXT)")


def save_trip(plan):
    title = f"{plan['destination']} ({len(plan['days'])} days)"
    run("INSERT INTO trips (title, plan) VALUES (?, ?)", (title, json.dumps(plan)))


def list_trips():
    return run("SELECT id, title FROM trips ORDER BY id DESC")


def load_trip(trip_id):
    rows = run("SELECT plan FROM trips WHERE id = ?", (trip_id,))
    return json.loads(rows[0][0]) if rows else None


def save_chat(thread_id, title):
    run("INSERT OR IGNORE INTO chats VALUES (?, ?)", (thread_id, title[:40]))


def list_chats():
    return run("SELECT thread_id, title FROM chats ORDER BY rowid DESC")
