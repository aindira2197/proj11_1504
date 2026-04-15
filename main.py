products = {
    "olma": 5000,
    "banan": 12000,
    "gilos": 15000
}

total = 0

while True:
    name = input("Mahsulot (stop=chiqish): ")
    if name == "stop":
        break

    if name in products:
        total += products[name]

print("Jami:", total)
