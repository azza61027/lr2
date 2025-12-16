import re
import os

# Регулярное выражение для надежного пароля
PASSWORD_PATTERN = re.compile(
    r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*()_+\-=\[\]{}|;:\'\",.<>?/~]).{8,}$'
)

def is_strong_password(password: str) -> bool:
    return bool(PASSWORD_PATTERN.fullmatch(password))

def extract_passwords_from_text(text: str) -> list:
    candidates = re.findall(r'[A-Za-z0-9!@#$%^&*()_+\-=\[\]{}|;:\'\",.<>?/~]{8,}', text)
    return [p for p in candidates if is_strong_password(p)]

def check_user_input():
    password = input("Введите пароль для проверки ")
    if is_strong_password(password):
        print("Пароль надежный")
    else:
        print("Пароль ненадежный")

def check_passwords_from_file(filepath: str) -> list:
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"Файл не найден: {filepath}")
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()
    return extract_passwords_from_text(text)

if __name__ == "__main__":
    check_user_input()
    print(check_passwords_from_file("passwords"))
    pass