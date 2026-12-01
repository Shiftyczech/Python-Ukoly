# příklad na seznam - tydení tabulka

teploty = [2, 5.3, 7.5, 10.2, 8.2, -5.3]
print(teploty)
print(teploty[0])  # první prvek
print(teploty[3])

# algortihmus pro výpočet průměrné teploty
soucet = 0
i = 0
while i < len(teploty):
    soucet += teploty[i]
    i += 1
prumer = soucet / len(teploty)

print("Teplota poslední den: ", teploty[len(teploty) - 1])
print("Teplota poslední den: ",  teploty[-1])

i = len(teploty)
    while i > 0:
        i -= 1
        print(teploty[i])

i = -1
while i >= -len(teploty):
    print(teploty[i])
    i -= 1