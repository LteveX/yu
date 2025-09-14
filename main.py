import random

specials = "+-/*!$#?=@"
digits = "1234567890"
lowercase = "abcdefghijklnopqrstuvwxyz"
uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

all_symbols = specials + digits + lowercase + uppercase

try:
    length = int(input("Введите длину пароля: "))
    if length < 6:  # минимально, чтобы вместить все категории
        raise ValueError("Длина пароля должна быть не меньше 6.")
except ValueError as e:
    print("Ошибка:", e)
    exit()

password_chars = [
    random.choice(specials),
    random.choice(specials),
    random.choice(digits),
    random.choice(digits),
    random.choice(lowercase),
    random.choice(uppercase),
]

password_chars += [random.choice(all_symbols) for _ in range(length - len(password_chars))]

random.shuffle(password_chars)

password = "".join(password_chars)

print("Сгенерированный пароль:", password)
