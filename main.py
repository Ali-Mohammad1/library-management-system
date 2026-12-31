import sys
from getpass import getpass
from Models import Book,Admin
from database import Create_Databases
from config import CLEAR_SCREEN,PASSWORD_RULES,MAX_LOGIN_ATTEMPTS,ACTIONS
from auth import validate_password
from time import sleep

def DISPLAY(A:dict):
    for key,value in A.items():
        print(f"{value} ({key})")

    Action = input("\nChoose one action: ")

    if not Action.isdigit():
        print("You should a choose number")
        sleep(1)

    if Action not in A.keys():
        print(f"number must be between 1 : {len(A.keys())}")
        sleep(1)

    
    return Action


def add_new_admin(admin):
    try:
        Id = input("ID: ")
        username = input("Username: ")

        print("---",PASSWORD_RULES)
        
        psw = getpass("Password: ")
        validate_password(password=psw)
        confirm = getpass("Confirm password: ")
        if psw != confirm :
            raise ValueError("Passwords do not match")

        is_super = input("Super Admin? (y/n): ").strip().lower()

        super = False
        
        if is_super == "y":
            super = True

        admin.add_admin(id=Id, username=username, password=psw, is_super=super)
        
        print("Admin added")

        CLEAR_SCREEN(1)

    except Exception as e:
        print(e)
        return None

    return Id,username,psw

def First_run():
    try:
        print("Create First Super Admin")
        username = input("Username: ")
        
        print("---",PASSWORD_RULES)
                
        psw = getpass("Password: ")

        validate_password(password=psw)

        confirm = getpass("Confirm password: ")

        if psw != confirm :
            raise ValueError("Passwords do not match")

        Admin.create_first(username=username,password=psw)
        return

    except ValueError as e:
        print(e)

    except Exception as e:
        print(e)

def log_in():
    for i in range(1,MAX_LOGIN_ATTEMPTS+1):
        try :
            id = int(input("ID: ").strip())
            psw = getpass("Password: ")

            admin = Admin.log_in(id=id,password=psw)

            if admin:
                return admin

            print(f"Wrong ID or Password {i}/{MAX_LOGIN_ATTEMPTS}")
            CLEAR_SCREEN(1)

        except ValueError :
            print("id must be a degit")
            CLEAR_SCREEN(1)

    return None

def Book_info():
    title = input("Title: ")
    author = input("Author: ")
    price = float(input("Price (EGP): "))
    quantity = int(input("Quantity: "))

    return Book(title=title,author=author,price=round(price),quantity=quantity)

def add_books(mode:str = "S"):
    mode = mode.upper()
    if mode not in ["S","M"]:
        # S = Single
        # M = Many
        raise ValueError("Mode must be Single or Many")


    match mode: 
        case "M":
            books = []
            times = 0
            while True:
                try:
                    book = Book_info()
                    books.append(book)

                    ask = input("\nTo add another click enter\nor (e,exit): ").lower().strip()

                    if ask != "":
                        CLEAR_SCREEN(.6)
                        print(f"{times+1} Books added")
                        break

                    CLEAR_SCREEN(.4)
                    times += 1
                    print(f"{times} Books added\n----")

                except Exception as e:
                    print("Skipped: ",e)

            return books


        case "S":
            book=Book_info()
            
            print("\nBook added")
            CLEAR_SCREEN(.8)
            return book
    

def change_password(Admin:Admin):
    old = getpass("Current Password: ")
    new = getpass("New Password: ")
    confirm = getpass("Confirm New Password: ")

    if new != confirm:
        raise ValueError("Passwords do not match")

    Admin.change_password(old_password=old,new_password=new)

    print("Password changed")
    CLEAR_SCREEN(1)


def main():
    Create_Databases()

    if not Admin.exists():
        First_run()
        print("\nFirst Super-Admin created with ID (1) as defualt")

    print("\nLog in to the system\n")
    admin = log_in()

    if admin is None:
        sys.exit("Access denied")

    if admin.is_super:
        ACTIONS["4"] = "Add an admin"

    while True:
        try:

            CLEAR_SCREEN(.2)
            print(f"--- {admin.username} ({admin.role}) ---\n")
            
            action = DISPLAY(A=ACTIONS)

            if action == "0":
                break
                sys.exit("Exit...")

            elif action == "1":
                book = add_books("S")
                admin.add_book(book)

            elif action == "2":
                books = add_books("M")
                admin.add_books(books=books)

            elif action == "3":
                change_password(Admin=admin)

            elif admin.is_super and action == "5":
                add_new_admin(admin=admin)
                CLEAR_SCREEN(1.2)

            else:
                continue

        except (ValueError,OverflowError,PermissionError) as e:
            print(e)
            CLEAR_SCREEN(1.2)

        except Exception as e:
            print(e)
            CLEAR_SCREEN(1.2)

    

if __name__ == "__main__":
    main()