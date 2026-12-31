import sqlite3
from config import USERS_DB , BOOKS_DB
from contextlib import contextmanager # To Support (with) with Gen

@contextmanager  # مزخرف يحوّل الدالة المولّدة إلى مدير سياق صالح مع with
def connect(db_path):
  con = sqlite3.connect(db_path) 
  try:  
    with (con):  # مدير سياق خاص بـ sqlite3: يبدأ معاملة (commit عند النجاح، rollback عند الخطأ)
      yield con  # يجمّد الدالة مؤقتًا ويسلّم con إلى (as con) في كتلة with الخارجية
  
  finally:
    con.close() 

def create_users_table():
        with connect(USERS_DB) as con:
            con.execute("""CREATE TABLE IF NOT EXISTS Members (
                Id INTEGER PRIMARY KEY,
                Username TEXT NOT NULL,
                Membership_Start_Date TEXT NOT NULL,
                Membership_End_Date TEXT NOT NULL
            )""")

        
            con.execute("""CREATE TABLE IF NOT EXISTS Admins (
                Id INTEGER PRIMARY KEY,
                Username TEXT NOT NULL UNIQUE COLLATE NOCASE,
                Password BLOB NOT NULL,
                Super_Admin INTEGER NOT NULL DEFAULT 0 CHECK (Super_Admin IN (0, 1))
            )""")

def create_books_table():
   with connect(BOOKS_DB) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS Books (
            Id INTEGER PRIMARY KEY AUTOINCREMENT,
            Title TEXT NOT NULL,
            Author TEXT NOT NULL,
            Price INTEGER NOT NULL CHECK (Price >= 0),
            Quantity INTEGER NOT NULL DEFAULT 0 CHECK (Quantity >= 0)
        )""")

def Create_Databases():
    create_books_table()
    create_users_table()