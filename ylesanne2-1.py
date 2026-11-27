from random import uniform as rand_float


INPUT_ERROR_MSG: str = "Sisestasite mõned vigased andmed!"


# 1. Juku - Tase 2
"""
a) Programm küsib eesnime.
Kui nimi on Juku (ka JUKU või juku), kuvatakse „Lähme Jukuga kinno!“, muidu „Täna kinno ei minda“.
Kui nimi on kirjutatud ainult suurtähtedega, lisa „Ära karju, Juku!“.
b) Kui kinno läheb Juku, küsi tema vanus ja vali pilet:
    alla 6 – tasuta,
    6–14 – lastepilet,
    15–65 – täispilet,
    üle 65 – sooduspilet,
    alla 0 või üle 100 – viga andmetes. 
    Kontrolli enne isdigit()-ga, et vanus on täisarv.
"""
print("Ülesanne nr.1 - Juku\n")
name: str = input("Sisestage oma nimi: ")
isJuku: bool = False
if name == "Juku" or name == "JUKU":
    print("Lähme Jukuga kinno!")
    isJuku = True
if name == "JUKU":
    print("Ära karju, Juku!") 


if isJuku:
    age = input("Sisestage oma vanus: ")
    if age.isdigit():
        age = int(age)
        ticket: str = ""
        if age < 6:
            ticket = "tasuta"
        elif age in range(6, 15):
            ticket = "lastepilet"
        elif age in range(15, 66):
            ticket = "täispilet"
        elif age in range(66, 101):
            ticket = "sooduspilet"
        if age < 0 or age > 100:
            print("viga andmetes")
        print(f"Teil tuleb osta {ticket}")


# 2. Pinginaabrid - Tase 2
"""
Küsi kahe inimese nimed.
Kontrolli isalpha()-ga, kas mõlemad nimed on ainult tähtedest.
Kui jah, teata, kas nad on täna pinginaabrid.
Muidu kuva veateade. Nimed kuva capitalize()-ga.
"""
print("\nÜlesanne.2 - Pinginaabrid\n")
first_name, second_name = input("Sisestage esimene nimi: "), input("Sisestage teine nimi: ")
correct_names: bool = True
if not first_name.isalpha():
    print("On viga esimeses nimes")
    correct_names = False
if not second_name.isalpha():
    print("On viga teises nimes")
    correct_names = False
# Saavad pinginaabriteks kui nende nimede esimesed tähed on samad
if correct_names and first_name[0] == second_name[0]:
    print("Teie saate pinginaabriteks")
else:
    print("Kahju, aga te ei saa pinginaabriteks")

# 3. Remont - Tase 2
"""
Küsi toa pikkus ja laius ning arvuta põranda pindala.
Küsi, kas kasutaja soovib remonti teha.
Kui jah, küsi ruutmeetri hind ja arvuta põranda hind.
Küsi ka, kas remonti teeb professionaal: siis küsi töö hind ruutmeetri kohta ja arvuta koguhind koos tööga.
"""
print("\nÜlesanne nr.3 - Remont\n")
width, length = input("Sisestage ristülikulise toa laius: "), input("Sisestage ristülikulise toa pikkus: ")
if width.isdigit() and length.isdigit():
    width, length = float(width), float(length)
    do_repair = input("Soovite remondi teha? (jah/ei): ")
    if do_repair in ["jah", "j", ""]:
        price_per_sqr_meter = input("Sisestage hind ühe ruutmetri eest: ")
        price_prof = 1
        if input("Kas tööd hakkab tegema professionaal? ") in ["jah", "j", ""]:
            price_prof = float(input("Sisestage palju maksab professionaali tehtud ruutmeeter: "))
        try:
            print(f"Remont maksab: {round(width * length * float(price_per_sqr_meter) * price_prof, 2)}$")
        except ValueError:
            print(INPUT_ERROR_MSG)
    elif do_repair != "no":
        print("Pidite sisestama kas 'jah' või 'ei'")
    else:
        print("Sisestasite mõned vigased andmed!")
   
# 4. Allahindlus - Tase 1
"""
Küsi toote alghind.
Kui alghind on üle 700 euro, arvuta hind 30% soodustusega, muidu jääb hind samaks.
Kuva lõplik hind kahe komakohaga.
"""
print("\nÜlesanne nr. 4 - Allahindlus\n")
price = input("Sisestage toode hind: ")
try:
    price = float(price)
    if price > 700:
        print(f"Allahindlusega 30% toode maskab teie jaoks: {round(price * 0.7, 2)}$")
    else:
        print(f"Teie ei saa allahindluse. Toode ikka maksab: {round(price, 2)}")
except ValueError:
    print(INPUT_ERROR_MSG)

# 5. Temperatuur - Tase 1
"""
Küsi toatemperatuur ja teata, kas see on üle 18 kraadi (soovitatav toasoojus talvel).
Temperatuur võib olla negatiivne või kümnendarv, seega kontrolli sisendit try/except abil.
"""
print("\nÜlesanne nr. 5 - Temperatuur\n")
try:
    NEEDED_TEMPERATURE: int = 18
    temperature = int(input("Sisestage teie toa temperatuur: "))
    if temperature >= NEEDED_TEMPERATURE:
        print("Teie tuba on piisavalt soe")
    else:
        print("Teil toas on liiga külm")
except ValueError:
    print(INPUT_ERROR_MSG)

# 6. Pikkus - Tase 1
"""
Küsi inimese pikkus sentimeetrites ja teata,
kas ta on lühike, keskmise pikkusega või pikk.
Piirid pane ise paika ja kirjuta need programmi algusesse kommentaarina.
"""
# < 161 - pole pikk
# in range(161, 181) - piisavalt pikk
# >= 181 - väga pikk
print("\nÜlesanne nr. 6 - Pikkus\n")
tall = input("Sisestage kui pikk olete santimeetrites: ")
try:
    tall = int(tall)
    if tall < 161:
        print("Te ei ole piisavalt pikk")
    elif tall in range(161, 181):
        print("Olete piisavalt pikk")
    else:
        print("Olete ülipikk!")
except ValueError:
    print(INPUT_ERROR_MSG)

# 7. Pikkus ja sugu - Tase 2 
"""
Täienda ülesannet 7: küsi lisaks sugu.
Meestele ja naistele on erinevad piirid (if teise if-i sees).
Sugu võib sisestada mis tahes kujul (M, m, mees, MEES).
Vale soo korral kuva veateade.
"""
print("\nTask nr. 7 - Pikkus ja sugu\n")

if isinstance(tall, int):
    gender = input("Nüüd sisestage, kas olete mees või naine (m/n): ")
    if gender.lower() in ["m", "mees"]:
        print("Siis teie jaoks uudiseid pole")
    elif gender.lower() in ["n", "naine"]:
        if tall < 151:
            print("Te ei ole piisavalt pikk")
        elif tall in range(151, 175):
            print("Olete piisavalt pikk")
        else:
            print("Olete ülipikk!")
    else:
        print(INPUT_ERROR_MSG)

# 8. Poes - Tase 3
"""
Küsi iga toote kohta eraldi,
kas kasutaja soovib seda osta: piim, sai, leib ja vähemalt kaks toodet veel.
Hinnad loo juhuslikult: round(random.uniform(0.5, 3), 2).
Kui kasutaja ostab, küsi kogus ja kontrolli isdigit()-ga.
Lõpus kuva tšekk: toode, kogus, hind, summa ja kõige all kogusumma.
"""
print("\nÜlesanne nr. 8 - Poes\n")
was_error: bool = False
receipt: float = 0
yes_options: list[str] = ["jah", "j", ""]

# Iga toode jaoks tuleb üks ja sama plokk, kus küsitakse selle ostmise soovi kohta.
# Kui vastus on jaatav, küsitakse ka kogus ning lisatakse lõpphind arvesse
milk:int = 0
MILK_PRICE: float = round(rand_float(0.5, 3), 2) 
if input("Soovite piima osta? ") in yes_options:
    try: 
        milk = int(input("Palju piimapakke ostate? "))
        if milk < 0:
            milk = 0
        receipt += (MILK_PRICE * milk)
    except ValueError:
        print(INPUT_ERROR_MSG)
        was_error = True


white_bread = 0
WHITE_BREAD_PRICE: float = round(rand_float(0.5, 3), 2)
if input("Soovite saia osta? ") in yes_options:
    try:
        white_bread = int(input("Palju saiapakke soovite osta? "))
        if white_bread < 0:
            white_bread = 0
        receipt += (WHITE_BREAD_PRICE * white_bread)
    except ValueError:
        print(INPUT_ERROR_MSG)
        was_error = True


bread = 0
BREAD_PRICE: float = round(rand_float(0.5, 3), 2)
if input("Soovite leiba osta? ") in yes_options:
    try:
        bread = int(input("Palju soovite leibapakke osta? "))
        if bread < 0:
            bread = 0
        receipt += (BREAD_PRICE * bread)
    except ValueError:
        print(INPUT_ERROR_MSG)
        was_error = True


eggs = 0
EGGS_PRICE: float = round(rand_float(0.5, 3), 2) 
if input("Soovite munasid osta? ") in yes_options:
    try:
        eggs = int(input("Palju munapakke soovite osta? "))
        if eggs < 0:
            eggs = 0
        receipt += (EGGS_PRICE * eggs)
    except ValueError:
        print(INPUT_ERROR_MSG)
        was_error = True


pasta = 0
PASTA_PRICE: float = round(rand_float(0.5, 3), 2) 
if input("Soovite makaroone osta? ") in yes_options:
    try:
        pasta = int(input("Palju makaroonipakke soovite osta? "))
        if pasta < 0:
            pasta = 0
        receipt += (PASTA_PRICE * pasta)
    except ValueError:
        print(INPUT_ERROR_MSG)
        was_error = True

if not was_error:
    print("------")
    print(f"piim    {milk} * {MILK_PRICE} = {round(milk * MILK_PRICE, 2)}$")
    print(f"sai     {white_bread} * {WHITE_BREAD_PRICE} = {round(white_bread * WHITE_BREAD_PRICE, 2)}$")
    print(f"leib    {bread} * {BREAD_PRICE} = {round(bread * BREAD_PRICE, 2)}$")
    print(f"munad   {eggs} * {EGGS_PRICE} = {round(eggs * EGGS_PRICE, 2)}$")
    print(f"makaroonid  {pasta} * {PASTA_PRICE} = {round(pasta * PASTA_PRICE, 2)}$")
    print(f"Kokku summa: {round(receipt, 2)}$")
    print("------")
else:
    print("Kuna sisestasite vigaseid andmeid, ei ole võimalik lõpphinda arvutada")
