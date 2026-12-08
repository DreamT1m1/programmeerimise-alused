#Ylesanne 3.3
#Tase 3


# 23. Sisestatakse N punkti koordinaadid. 
# Leia, mitu neist punktidest jääb ringi sisse, mille raadius on R ja keskpunkt on punktis (a, b).
print("Ülesanne 23")
while True:
    try:
        r = float(input("Sisestage ringi raadius => "))
        break
    except ValueError:
        print("Sisestasite vigased andmed.")
while True:
    try:
        a = float(input("Sisestage ringi keskpunkti esimene koordinaad => "))
        b = float(input("Sisestage ringi keskpunkti teine koordinaad => "))
        break
    except ValueError:
        print("Sisestasite valed andmed.")
while True:
    count = input("Sisestage punktide arvu number => ")
    if not count.isdigit():
        print("Sisestasite vigase väärtuse.")
    else:
        count = int(count)
        break
for i in range(count):
    while True:
        try:
            x = float(input("Sisetage punkti esimene koordinaad => "))
            y = float(input("Sisetage punkti teine koordinaad => "))
            break
        except ValueError:
            print("Sisestasite vigased andmed.")
    d = ((x - a) ** 2 + (y - b) ** 2) ** 0.5
    if d <= r:
        print("Antud punkt jääb ringi sisse.")
    else:
        print("Antud punkt ei jää ringi sisse.")
print()

# 25. Antud on naturaalarv N. 
# Leia, mitu naturaalarvu, mis ei ole suuremad kui N, ei jagu ühegi arvuga 2, 3 või 5.
print("Ülesanne 25")
n = input("Sisestage natuaalarv => ")
while not n.isdigit():
    n = input("Sisestatud väärtus peab olema natuaalarv => ")
n = int(n)
count = 0
for i in range(1, n + 1):
    if i % 2 != 0 and i % 3 != 0 and i % 5 != 0:
        count += 1
print(f"Arvust 1 kuni {n} ei jagu 2'ga, ega 3'ga, ega 5'ga: {count} arvu\n")

# 26. Kaks kahekohalist arvu, mis on kirjutatud üksteise järele, moodustavad neljakohalise arvu. See neljakohaline arv jagub nende kahe arvu korrutisega. Leia need arvud.
print("Ülesanne 26")
flag = False
temp = None
a, b = None, None
for i in range(10, 99):
    for j in range(10, 99):
        temp = int(str(i) + str(j))
        if temp % (i * j) == 0:
            a, b = i, j
            flag = True
            break
    if flag:
        break
if temp and a and b:    
    print(f"Leitud arv: {temp}. {a} '+' {b} on {temp}, mis jagub antud arvude korrutisega {a * b}.")
else:
    print("Arvu ei leitud")
print()
# 27. Antud on kaks kahekohalist arvu A ja B.
    # Nendest tehakse kaks neljakohalist arvu: esimene on A ja selle järel B, teine on B ja selle järel A.
# Leia arvud A ja B, kui esimene neljakohaline arv jagub 99-ga ja teine 49-ga.
print("Ülesanne 27")
a, b = None, None
first, second = None, None
flag = False
for i in range(10, 99):
    for j in range(10, 99):
        first = int(str(i) + str(j))
        second = int(str(j) + str(i))
        if first % 99 == 0 and second % 49 == 0: 
            a, b = i, j
            flag = True
            break
    if flag:
        break
if a and b and first and second:
    print(f"Leitud arvud: {a} ja {b}")
    print(f"{first} jagub 99'ga ja {second} jagub 49'ga")

