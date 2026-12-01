# Riietuse nõuandja
# Programm küsib nime, temperatuuri ja vihma
# ning soovitab, mida selga panna.

nimi = input("Sisesta oma nimi: ").strip()
if not nimi.isalpha(): # Koolonit ei olnud
    print("Nimi peab olema ainult tähtedest!")
    nimi = "sõber"
# nimi.capitalize(): Vana variant. Tagastab str tüübi väärtuse. Muidu ei tee enam midagi
nimi = nimi.capitalize() # Uus variant. Kuna str tüübi meetod tagastab väärtuse, peab seda mingile muutujale andma

try:
    temp = float(input("Mitu kraadi on õues? ")) # Muutsin int() float() peale, kuna küsime temperatuuri
except ValueError:
    print("Temperatuur peab olema arv! Võtan 0 kraadi.")
    temp = 0

vihm = input("Kas sajab vihma? (jah/ei) ").strip()
# Siin oli terve if-else plokki loogika katki. Vahetasin if-lausete kohad
# nii, et kõrgema temperatuuri väärtuse puhul kontrolliti seda ennem ning
# et pakutud riietus oleks samuti õige temperatuuri all
if temp >= 15:
    riided = "T-särk"
elif temp < 15 and temp >= 5:
    riided = "kerge jope"
elif temp < 5 and temp >= -10:
    riided = "soe jope ja müts"
else:
    riided = "talvejope, müts ja kindad"

if vihm.lower() == "jah": # Üks võrdumärk oli puudu. Lisasin meetodi lower().
    riided += " ja vihmavari" # Muutsin "=" "+=" peale.

# Teeme lisaülesanne. Küsime tuule kiirust
try:
    tuule_kiirus = float(input("Sisesta tuule kiirus (m/s): "))
except ValueError:
    print("Kiirus peab olema täis- või ujuvkomaarv. Võtan tuulekiiruse 10 m/s")
    tuule_kiirus = 10

if tuule_kiirus > 10:
    riided += " ja tuulekindel jope"

print(f"{nimi}, õues on {temp} kraadi. Pane selga: {riided}.") # f-tähemärk oli puudu

if temp >= 25 and vihm != "jah": # Vahetasin "or" "and" peale
    print("Ära unusta päikesekreemi!")
elif temp <= -20:
    print("Väga külm! Mõtle, kas pead üldse välja minema.")


