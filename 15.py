codes = input().split()
codes = codes.upper()
items = {
    "T": ["Tea", 10],
    "C": ["Coffee", 15],
    "S": ["Samosa", 12],
    "V": ["Vada", 8],
    "P": ["Puff", 20]
}
order = ["T", "C", "S", "V", "P"]
count = {
    "T": 0,
    "C": 0,
    "S": 0,
    "V": 0,
    "P": 0
}
invalid = 0
total = 0
for code in codes:
    if code in items:
        count[code]+= 1
    else:
        invalid+= 1
for code in order:
    if count[code] > 0:
        name = items[code][0]
        price = items[code][1]
        amount = count[code] * price
        total = total + amount
        print(name, "x", count[code], "=", amount)
print("Invalid codes:", invalid)
print("Total:", total)