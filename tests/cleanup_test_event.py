import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import DB_PATH
import sqlite3

def delete_test_event():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM events WHERE event = 'Test Past Event'")
    conn.commit()
    print(f"Deleted {c.rowcount} test events.")
    conn.close()

if __name__ == "__main__":
    delete_test_event()
