from random import choice


LIFES: int = 6

print("""
██╗    ██╗ ██████╗ ██████╗ ██████╗ ██╗     ███████╗
██║    ██║██╔═══██╗██╔══██╗██╔══██╗██║     ██╔════╝
██║ █╗ ██║██║   ██║██████╔╝██║  ██║██║     █████╗
██║███╗██║██║   ██║██╔══██╗██║  ██║██║     ██╔══╝
╚███╔███╔╝╚██████╔╝██║  ██║██████╔╝███████╗███████╗
 ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝ ╚══════╝╚══════╝
      """)

words: list[str] = [
    "ahven", "ainus", "alati", "elama", "emake",
    "haige", "homme", "ilves", "jänes", "jääda",
    "kalju", "kange", "karu", "kassi", "kella",
    "kirju", "kodus", "koera", "kohvi", "kulda",
    "kunst", "kuula", "leida", "linna", "looma",
    "marja", "musta", "naine", "nädal", "päike",
    "pilve", "rõõmu", "sõber", "taevas", "tants",
    "teema", "tuli", "vaade", "vana", "vesi",
    "õigus", "õnnel", "öösel", "aken", "armas",
    "eesti", "kodu", "mets", "meri", "paber"
]

while True:
    lifes_left: int = LIFES
    guessed: bool = False
    word = list(choice(words))
    guessed_indexes = list()
    guessed_indexes_wrong_place = list()
    tried_letters = list()

    # Üks mäng käib kuni vähemalt 1 elu on alles või sõna on ära arvatud
    while lifes_left > 0:
        print(f"Teie elud: {lifes_left}")

        # Krüpteerime sõna
        encrypted_word: list[str] = [letter if i in guessed_indexes
                                       else '_' 
                                       for i, letter in enumerate(word)]
        for letter, i in guessed_indexes_wrong_place:
            if encrypted_word[i] == "_":
                encrypted_word[i] = letter + "*"
        
        # Tühistame vihjed peale iga iteratisooni
        guessed_indexes.clear() 
        guessed_indexes_wrong_place.clear()

        print(f"Ära proovitud tähed: {', '.join(sorted(tried_letters))}")
        print(f"Teie sõna: {' '.join(encrypted_word)}", sep=" ", end="\n\n")
        
        # Küsime mängijalt sõna
        input_word = input(f"Pakkuge oma sõna pikkusega {len(word)} > ")
        while not input_word.isalpha() or not len(input_word) == len(word):
            input_word = input(f"Vigased andmed. Pakkuge oma sõna pikkusega {len(word)} > ")
        
        # Kontrollime sisestatud sõna ja mängu poolt pakutud sõna
        if input_word != "".join(word):
            for i in range(len(input_word)):
                letter = input_word[i]
                if letter == word[i]:
                    guessed_indexes.append(i)
                elif letter in word and word.count(letter) == 1:
                    guessed_indexes_wrong_place.append([letter, i])
                elif letter not in tried_letters:
                    tried_letters.append(letter)
            lifes_left -= 1
        else:
            print("ARVATUD ÄRA!")
            guessed = True
            break
    if not guessed:
        print(f"Kaotus. Teie sõna oli: {''.join(word)}")
    if not input("Alustada uus mäng? (jah/ei)> ") in ["jah", "j", ""]:
        break
