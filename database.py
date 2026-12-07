import sqlite3

def get_connection():
    conn = sqlite3.connect("iot.db")
    return conn
