print("*** Arvude mäng ***")
print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
while True: # Parandatud. 1 -> True. Kuigu True on keele mõttes ja False - 0, kasuteme ikka True/False.
    try:
        a = abs(int(input("Sisesta täisarv => "))) # Oli sulg puudu
        break
    except ValueError:
         print("See ei ole täisarv")
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
if a == 0: # Tühikuid ei olnud
    print("Nulliga pole mõtet midagi teha")
else:
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.\n") # Panin üleliiglse print() asemel "\n"
    c = b = a # Tühikud puudusid. "==" asemel peaks olema "="
    paaris = 0 # Tühikud puudusid. "==" asemel peaks olema "="
    paaritu = 0 # "==" asemel peaks olema "="
    while b > 0: # Oli ";". Peaks olema ":"
            if b % 2 == 0: # "=" asemel peaks olema "=="
                    paaris =+ 1
            else:
                    paaritu =+ 1
            b //= 10 # Kirjutasin lühivariand b = b // 10
    
    print("Paaris:", paaris)
    print("Paaritu:", paaritu)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("*Pöörame* sisestatud arvu ümber")
    print()
    b = 0 # Tühikud puudusid
    while a > 0: # Puudus koolon
        number = a % 10
        a = a // 10
        b = b * 10
        b += number # Kõigepealt oli =+
    print("*Pööratud* arv", b)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Kontrollime Syracuse’i hüpoteesi") # Üleliigne sulg
    print()
    count = 0 # Lisaülesanne
    max_num = None
    if c % 2 == 0: # Puduus üks "="
        print(f"{c} - Paaris arv. Jagame 2-ga.")
    else:
        print(f"{c} - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")
    while c != 1:
            if c % 2 == 0: # Puudus üks "="
                    c //= 2 # Lühivariand c = c // 2
            else:
                c = (3 * c + 1) // 2 # Puudusid tühikud. Üleliigne "="
            count += 1
            
            #Lisaülesanne
            if max_num is None:
                max_num = c
            else:
                if c > max_num:
                    max_num = c

            print(c, end=" ") # end atribuut oli kirjutamata
    print()
    print(f"Kordusi: {count}")
    print(f"Suurim arv jadas: {max_num}")
    print("Teoreem on tõestatud") # '' Üleliigsed
