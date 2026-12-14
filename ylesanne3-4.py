from random import randint


# Loomakesed
# Nr. 1
n = input("[SISEND] Sisestage loomakeste arv > ")
while not n.isdigit():
    n = input("[SISEND] Sisestasite vale väärtuse > ")
n = int(n)
for _ in range(n):
    print(" ^---^", end="  ")
print()
for _ in range(n):
    print("( o o )", end=" ")
print()
for _ in range(n):
    print("! = 1/)", end=" ")
print()

# Nr. 2
n = input("[SISEND] Sisestage täisarv > ")
while not n.isdigit():
    n = input("[SISEND] Sisestasite vale väärtuse > ")
n = int(n)
k = input("[SISEND] Sisestage astendaja > ")
while not k.isdigit():
    k = input("[SISEND] Sisestasite vale väärtuse > ")
k = int(k)
current: int = 1
result: int = current ** k
while result <= n * 100:
    print(result, end=" ")
    current += 1
    result = current ** k
print()
    
# Nr. 3
students: int = randint(10, 30)
min_grade: int = randint(1, 5)
max_grade: int = randint(1, 5)
for _ in range(students - 2):
    grade: int = randint(1, 5)
    if grade < min_grade:
        min_grade = grade
    if grade > max_grade:
        max_grade = grade
print(f"[VÄLJUND] Suurim hinne: {max_grade}")
print(f"[VÄLJUND] Väikseim hinne: {min_grade}")

# Nr. 4
print("[VÄLJUND] Kõigepealt on meil 1 rakk")
print(f"[VÄLJUND] Iga 3 tunni järel jagub see kaheks")
current_cells: int = 1
for i in range(8):
    print(f"[VÄLJUND] {3 * (i + 1)} tunni pärast on meil {2 ** (i + 1)} rakku")

# Nr. 5
k = input("[SISEND] Sisesta kotlettide arv > ")
while not k.isdigit():
    k = input("[SISEND] Sisestasite vigased andmed. Proovige veel > ")
k = int(k)
m = input("[SISEND] Sisesta palju kotlette mahub pannile > ")
while not m.isdigit():
    m = input("[SISEND] Sisestasite vigased andmed. Proovige veel > ")
m = int(m)
total_pans: int = 0
last_patties: int = 0
i: int = 0
while i != k:
    i += 1
    last_patties += 1
    if i % m == 0:
        total_pans += 1
        last_patties = 0

print(f"[VÄLJUND] Tuleb praadida {total_pans} pannitäit")
print(f"[VÄLJUND] Viimasele pannile jääb {last_patties} kotlette ")

