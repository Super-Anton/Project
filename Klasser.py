import time
import Print_modul
from termcolor import colored

#Klasser
class Player():
    def __init__(self,lvl,str,hp,inv):
        self.lvl = lvl
        self.str = str
        self.maxhp = 2*lvl + 3
        self.hp = hp
        self.inv = inv

    def lvlup(self):
        print ("Du besegrade monstret och lvlade up")
        self.lvl = self.lvl + 1
        self.hp = self.hp + 1
        self.str = self.str + 2

    def inventory_add (self,item):
        if len(self.inv) == 5:
            utskrifts_ordning = 1
            print ("Ditt inventory är fullt, vad vill du ta bort?")
            for i in self.inv:
                print(f"[{utskrifts_ordning}], ", end="")
                print (f"{i.item_info()}, ")
                utskrifts_ordning = utskrifts_ordning + 1
            print ("[6] Släng din nya pryl")
            while True:
                item_svar = input("")
                try:
                    int_item_svar = int(item_svar)
                    break
                except:
                    print("Du måste skriva siffror")

            for i in range (0,6):
                if int_item_svar == 6:
                    break
                elif int_item_svar == i+1:
                    gamla = self.inv.pop(i)
                    self.inv.append(item)
                    self.str = self.str + item.bonus
                    self.str = self.str - gamla.bonus
                break
        else:
            self.inv.append(item)
            self.str = self.str + item.bonus

    def stat_print (self):
        print (f"Din hälsa är {self.hp}")
        print (f"Din styrka är {self.str}")
        print (f"Du är på våning {self.lvl}")
        
        for Item in self.inv:
            print (f"{Item.name}, ", end="")
            print (f"{Item.förklaring}, ", end="")
            print (f" +{Item.bonus}")

    def skada(self,antal):
        self.hp = self.hp - antal

    def return_värde(self, attribut):
        if attribut == "lvl":
            return self.lvl
        elif attribut == "str":
            return self.str
        elif attribut == "hp":
            return self.hp

class Item():
    def __init__(self, name, förklaring, bonus, color):
        self.name = name
        self.förklaring = förklaring
        self.bonus = bonus
        self.color = color
        
    def item_info(self):
        print(colored(f"{self.name}, ", self.color), end="")
        time.sleep(0.4)
        print(f"{self.förklaring}, ",end="")
        time.sleep(0.4)
        print (f"+{self.bonus} STR")
