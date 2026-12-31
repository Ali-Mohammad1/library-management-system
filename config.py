# config.py
from pathlib import Path
import string
import os
from time import sleep
import sys

def CLEAR_SCREEN(seconds=1.5):
    if seconds > 0:
        sleep(seconds)
        os.system('cls' if os.name == 'nt' else 'clear')
        return
    
    os.system('cls' if os.name == 'nt' else 'clear')
    


# مجلد المشروع الأساسي (يعمل بغض النظر عن مكان تشغيل السكربت)
BASE_DIR = Path(__file__).resolve().parent

# مسار ملف قاعدة بيانات SQLite3 المحلية
USERS_DB = BASE_DIR / "Users.db"
BOOKS_DB = BASE_DIR / "Library.db"

# إعدادات كلمة السر والأمان
MIN_PASSWORD_LENGTH = 8
PASSWORD_SYMBOLS = string.punctuation
BCRYPT_ROUNDS = 12  # توازن جيد بين الأمان والسرعة
MAX_PASSWORD_LENGTH = 64
MAX_LOGIN_ATTEMPTS = 3     # [جديد]
MAX_USERNAME_LENGTH = 14   # [جديد] كان رقماً مكتوباً داخل user.py

# مدة الاشتراك الافتراضية بالأيام
DEFAULT_SUBSCRIPTION_DAYS = 30

# صيغة التاريخ الموحدة في المشروع
DATE_FORMAT = "%Y-%m-%d"


PASSWORD_RULES = f"""
1- English characters only
2- {MIN_PASSWORD_LENGTH} to {MAX_PASSWORD_LENGTH} characters
3- Uppercase, lowercase, number and symbol
"""

ACTIONS = {
"0":"Exit",
"1":"Add one book",
"2":"Add many books",
"3":"Change password"}