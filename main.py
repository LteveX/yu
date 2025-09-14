import random

symbols = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

length_str = input("Введите желаемую длину пароля: ")
try:
    length = int(length_str)
    if length <= 0:
        raise ValueError("Длина должна быть положительным числом.")
except ValueError:
    print("Ошибка: введите корректное положительное целое число для длины пароля.")
    raise SystemExit(1)


generated_password = ""

for _ in range(length):
    generated_password += random.choice(symbols)


print("Сгенерированный пароль:", generated_password)
