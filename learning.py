import random

names = ["ronda", "amar", "arka", "renza"]

random_name = random.choice(names)

number = random.randint(1, 20)

print(random_name)

print(number * 5)

score = (number * 5)


if score == 100:
    mail = ("perfect")
elif score < 75:
    mail = ("bad")
elif score > 75:
    mail = ("good")
elif score == 75:
    mail = ("average")

print(mail)
