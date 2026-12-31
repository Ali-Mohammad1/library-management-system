from abc import ABC,abstractmethod
from config import (BOOKS_DB
,USERS_DB,DATE_FORMAT,
CLEAR_SCREEN,MAX_USERNAME_LENGTH)
from auth import verify_password,hash_password
import sqlite3
from .book import Book
from database import connect

def handle_username(value:str):
    value = value.strip()
    if not 0 < len(value) <= MAX_USERNAME_LENGTH:
        raise ValueError(f"Username length must be more th 0 and less than {MAX_USERNAME_LENGTH + 1}")

    return value

class Person(ABC):
    def __init__(self,ID:int,username:str):
        self._ID = ID
        self._username = handle_username(username)

    @property
    def username(self):
        return self._username
    
    @username.setter
    def username(self, value):
        self._username = handle_username(value)

    @property
    def ID(self):
        return self._ID

    @abstractmethod
    def role(self):
        ...




class Admin(Person):
    def __init__(self,ID:int,username:str,is_super:bool = False):
        super().__init__(ID=ID,username=username)
        self.is_super = is_super

    @property
    def role(self):
        return "Super Admin" if self.is_super else "Admin"

    @staticmethod
    # first run
    def exists() -> bool:
        with connect(USERS_DB) as con:
            check = con.execute("SELECT 1 FROM Admins").fetchone()

            if check is not None:
                return True
            
            else:
                return False

    @classmethod
    def create_first(cls,username:str,password:str):
        if cls.exists():
            raise PermissionError("A Super Admin already Exists")

        username = handle_username(username)
        psw = hash_password(password)

        with connect(USERS_DB) as con:
            con.execute("""INSERT INTO Admins (Id, Username, Password, Super_Admin)
            VALUES (1,?,?,1)""",(username,psw,))
            return cls(1,username,True)


    @classmethod
    def log_in(cls,id:int,password:str):

        with connect(USERS_DB) as con:
            row = con.execute(
                "SELECT Id, Username, Password, Super_Admin "
                "FROM Admins WHERE Id = ?",
                (id,)).fetchone()

            if row and verify_password(password,row[2]):
                return cls(row[0],row[1],bool(row[3]))
            
            return None


    def add_admin(self,id:int,username:str,password:str,is_super:bool = False):

        if not self.is_super:
            raise PermissionError("Only a Super Admin can add admins.")

        if id <= 0:
            raise ValueError("ID must be a positive number")

        values = (id,handle_username(username),
            hash_password(password),int(is_super))

        try:
            with connect(USERS_DB) as con :
                con.execute("INSERT INTO Admins (Id,Username, Password, Super_Admin) VALUES (?,?, ?, ?)", values)

        except sqlite3.IntegrityError as e:
            raise ValueError("ID or Username already exists") from e

    def change_password(self,old_password:str,new_password:str):
        with connect(USERS_DB) as con:
            row = con.execute("SELECT Password FROM Admins WHERE Id = ?",
                (self.ID,)).fetchone()

            if row is None or not verify_password(old_password,row[0]):
                raise ValueError("Wrong Password")

            con.execute("UPDATE Admins SET Password = ? WHERE Id = ?",
                (hash_password(new_password), self.ID))

    def add_books(self,books):

        if not all(isinstance(b,Book) for b in books):
            raise TypeError("Every item must be a book")

        rows = [(b.title,b.author,b.price,b.quantity) for b in books]

        with connect(BOOKS_DB) as con:
            
            con.executemany("INSERT INTO Books (Title, Author, Price, Quantity) "
                            "VALUES (?, ?, ?, ?)", rows)   # [إصلاح] VALUES
        return len(rows)

    def add_book(self,book):
        self.add_books([book])

        
            