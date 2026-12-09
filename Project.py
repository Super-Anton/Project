# Project om en övergiven ingenjör


# importeringar
import sys
import random
import time
import Print_modul
import Klasser
from termcolor import colored


# Klasser
spelare = Klasser.Player(1,5,10,[])  #lvl,str,hp,inv
antal_dappar = 0 

laserpistol = Klasser.Item("Laserpistol", "Den är miljövänlig för att den går på el. Du kan sjuta ihjäl monster enkelt", 7, 'orange')
axe = Klasser.Item("Yxa", "chopp chopp chopp", 6, 'yellow')
matkniv = Klasser.Item("Matkniv", "Öka din skada med denna vassa egg", 5, 'cyan')
metallstav = Klasser.Item("Metallstav", "stav av metall", 4, 'blue')
bunch_of_cats = Klasser.Item("katter", "Hissande konpanioner som använder sina vassa klor för dig", 2, 'green')
vapen_som_gör_2_skada = Klasser.Item("Vapen som gör 2 skada", "Det behövs ingen annan förklaring", 3, 'blue')
plastkniv = Klasser.Item("Plastkniv", "Bättre än inget... eller så är inget bättre", 1, 'green')
skit = Klasser.Item("Skit...", "Inget är definitivt bättre", 0, (123,88,4))

items = [laserpistol, axe, matkniv, metallstav, bunch_of_cats, vapen_som_gör_2_skada, plastkniv, skit]

# Funktioner
def dice (min,max):
    slumptal = random.randint(min,max)
    return slumptal

def chest (spelare: Klasser.Player):
    items = [laserpistol, axe, matkniv, metallstav, bunch_of_cats, vapen_som_gör_2_skada, plastkniv, skit]
    in_chest = ["heal", "strength_bonus", "Item"]
    weight = [1, 2, 1] #Sannolikheter saker i kista (behövs ändras)
    chest_resultat = random.choices(in_chest, weights=weight, k=1) [0]
    if chest_resultat == "heal":
        spelare.hp = spelare.hp + 5
        print ("Du hittade ett elixir som gav dig 5 hälsa")
    elif chest_resultat == "strength_bonus":
        spelare.str = spelare.str + 2
        print ("Du hittade ett elixir som gav dig 2 str")
    elif chest_resultat == "Item":
        weight = [1, 2, 3, 4, 5, 4, 5, 2] #Sannolikeheter över items
        picked_item = random.choices(items, weights = weight, k=1) [0]
        return(picked_item)
    

def open_door ():
    results = ["Monster", "Trap", "Chest"]
    weight = [2,1,3] #Sannolikeheter bakom dörren (1,1,2)
    picked_door = random.choices(results, weights=weight, k=1) [0]
    if picked_door == "Monster":
        print ("Det finns en monster bakom dörren. Bakom den ser du trappan till nästa våning.")
    elif picked_door == "Trap":
        possible_trap = ["Du rörde handtaget och PANG exploderade bomben bakom den. Du tar ", "Det var en elak dörr! Dörren slår dig! Du tar ", "Elkablen ramlade på handtaget och du fick en el-shock. Du tar ", "Så fort du rörde handtaget föll det ner en sten från taket. Du tar ", "Det finns en kista bakom dörren. Du går till kistan. Kistan BITER DIG! Jävla Mimic! du tar "]
        weight = [1,1,1,1,2] #Sannolikheter av traps
        trap = random.choices(possible_trap, weights = weight, k=1) [0]
        Print_modul.slow_print(trap)
        trap_damage = dice (1,5)
        print(f"{trap_damage} skada.")
        spelare.skada(trap_damage)
        if spelare.hp <= 0:
            Print_modul.slow_print("Du Dog eyyyyy fucking lossser ez - Trap (troligen)")
            sys.exit()
    elif picked_door == "Chest":
        Print_modul.slow_print(f"Det finns en kista bakom dörren. \n")
    return (picked_door)


def create_monster(spelare: Klasser.Player):
    monster_str = dice(3,7) + 2 * spelare.lvl
    return monster_str


def fight(spelare: Klasser.Player, monster_str, antal_dappar):
    if monster_str < spelare.str:
        print ("Du besegra monstret! Gå upp för trappan för att rädda ditt vän nu.")
        spelare.lvlup()
        if spelare.lvl == 10:
            print (Print_modul.winst_lore)
            if(antal_dappar > 0):
                print("Glenn följer också med!")
            sys.exit()
    elif monster_str > spelare.str:
        print (f"Nästan! den var bara lite starkare än dig. Du tar {monster_str-spelare.str} skada.")
        spelare.hp -= (monster_str - spelare.str)
        if spelare.hp <= 0:
            print ("Du Dog eyyyyy fucking lossser ez - monstret (troligen)")
            sys.exit()
    elif monster_str == spelare.str:
        if(antal_dappar == 0):
            Print_modul.slow_print("Du stirrar på monstret som stirrar tillbaka... ")
            time.sleep(0.1)
            Print_modul.slow_print("Ni dappar så att det låter över hela våningen.")
            time.sleep(0.1)
            Print_modul.slow_print("Du blev kompis med monstret Glenn, och monstret låter dig gå upp för trappan!")
            time.sleep(0.1)
            Print_modul.slow_print("Men tyvvär så rasade trappan sönder när ni dappade.")
            time.sleep(0.1)
            Print_modul.slow_print("Du får hitta en annan trappa")
            antal_dappar = antal_dappar + 1
        else:
            Print_modul.slow_print("Det var Glenn!")
            Print_modul.slow_print("Du dappade Glenn, trappan rasade, du får hitta en ny trappa.")
            antal_dappar = antal_dappar + 1
            

    elif monster_str - spelare.str < 4:
        print (f"Oof, Den var mycket starkare än dig. Du tar {monster_str - spelare.str} skada.")
        spelare.hp -= (monster_str - spelare.str)
        if spelare.hp <= 0:
            print ("Du Dog eyyyyy fucking lossser ez - monstret (troligen)")
            sys.exit()

    else:
        print (f"ouch, Den var oerhört stark. Du tar {monster_str - spelare.str} skada.")
        spelare.hp -= (monster_str - spelare.str)
        if spelare.hp <= 0:
            print ("Du Dog eyyyyy fucking lossser ez - monstret (troligen)")
            sys.exit()



def try_int (sträng):
    try:
        sträng = int(sträng)
    except:
        print ("du måste skriva siffor")
    return sträng
    

#HuvudProgram
# Start meny
print(Print_modul.Title)


while True:
    Print_modul.start_test()
    svar_start = input ("")
    svar_start = try_int(svar_start)
    if svar_start == 1:
        break
    elif svar_start == 2:
        Print_modul.slow_print(Print_modul.lore)
    elif svar_start == 3:
        for i in Print_modul.credits:
            print(i)
            time.sleep(0.2)
    elif svar_start == 4:
        print ('"Only winning move is not to play - tzun szu"')
        sys.exit()

# Startat spel
while True:  # Det här är ett test
    Print_modul.dörr_text()
    svar_dörr = input ("")
    svar_dörr == try_int(svar_dörr)

    if svar_dörr == "1" or svar_dörr == "2" or svar_dörr == "3":
        rum = open_door()
        if rum == "Chest":
            chest_result = chest(spelare)
            if chest_result in items:
                chest_result.item_info()
                spelare.inventory_add(chest_result)
        elif rum == "Monster":
            print (f"Du ser ett läskigt monster. \n Vad vill du göra? \n [1] Slåss \n [2] lämna")
            monster_svar = input ("")
            monster_svar == try_int(monster_svar)
            if monster_svar == "1":
                fight(spelare,create_monster(spelare), antal_dappar)
            elif monster_svar == "2":
                print("Du lämnade rummet och kände hur den ändrades bakom dig.")
    elif svar_dörr == "4":  # Denna del funkar
        spelare.stat_print ()