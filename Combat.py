import random
import math


class Character:
    def __init__(self, name, lv, hp, HP, ATK, DEF, exp=0, EXP=0, AGL=0, luck=0):
        # Base attributes
        self.name = name  # name
        self.lv = lv  # level
        self.exp = exp  # experience
        self.EXP = EXP  # experience needed for upgrade
        self.hp = hp  # current health
        self.HP = HP  # Max health
        self.ATK = ATK  # attack
        self.DEF = DEF  # defend
        self.AGL = AGL  # Agility
        self.luck = luck if luck < 100 else 100  # Luck (0~100)
        self.crit = round(math.tan(luck / 148.2), 2)  # Critical
        self.Dodge = round(math.tan((luck * 0.5 + AGL * 0.5) / 148.2) / 3, 2)  # Dodge

    def __repr__(self):  # Display character information
        return f"{self.name}\n" \
               f"LVL:{self.lv}\tEXP:{self.exp}/{self.EXP}\n" \
               f"HP:{self.hp}/{self.HP}\n" \
               f"ATK:{self.ATK}\tDEF:{self.DEF}\n" \
               f"Luck:{self.luck}\tAgility:{self.AGL}\n" \
               f"Critical:{self.crit}\tDodge:{self.Dodge}\n"

    def level_up(self):  # Character level up
        if self.exp >= self.EXP:
            self.lv += 1
            self.exp = self.exp - self.EXP
            self.EXP = int((self.EXP + self.lv) / (self.lv / (self.lv + 1)))
            self.HP += 10
            self.hp = self.HP
            self.ATK += 5
            self.DEF += 2
            self.AGL += 1
            print(self.name, "Level Up！！")
            print("HP increase", 10)
            print("ATK increase", 5)
            print("DEF increase", 2)
            print(self.__repr__())  # Print information after level up
            return True
        return False


def battle(P, E):  # P: Player  E: Enemy
    x = random.randint(1, 10)  # Who attacks first

    def Get_input():
        return input(f"What will {P.name} do?\n1. Attack\n2. Defend\n3. Dodge\nChoose: ")

    def player_action():
        while True:
            action = Get_input()
            if action in ["1", "2", "3"]:
                return action
            else:
                print("Invalid choice, please try again.")

    while True:  # Keep the battle loop until one side is defeated
        if x > 1:  # Player attacks first
            print("\n*** Player's Turn ***")
            action = player_action()  # Ask player for their choice

            # Player's action processing
            if action == "1":  # Player chooses to attack
                crit_rate = random.uniform(0, 1)  # Critical hit rate
                ATK1 = P.ATK * 2 if P.crit > crit_rate else P.ATK  # Player critical attack
                P_damage = int(ATK1)  # Player attack, ignore defense
                E.hp -= P_damage
                print(f"{P.name} dealt {P_damage} damage to {E.name}")
                if E.hp <= 0:
                    print(f"{E.name} is dead. {P.name} wins!")
                    P.exp += E.exp
                    print(f"{P.name} gained {P.exp} experience")
                    if P.level_up():  # Check for level up
                        E.update()
                    break

            elif action == "2":  # Player chooses to defend
                print(f"{P.name} is defending!")

            elif action == "3":  # Player chooses to dodge
                print(f"{P.name} is trying to dodge!")

            # Enemy's turn to attack (if still alive)
            if E.hp > 0:
                print("\n*** Enemy's Turn ***")
                crit_rate = random.uniform(0, 1)  # Critical hit rate
                ATK2 = E.ATK * 2 if E.crit > crit_rate else E.ATK  # Enemy critical attack

                if action == "2":  # Player defended
                    DEF1 = P.DEF  # Player defense
                    if DEF1 >= ATK2:
                        E_damage = 0  # If defense is higher than attack, no damage
                    else:
                        E_damage = ATK2 - DEF1  # Calculate damage if attack > defense
                    print(f"{E.name} dealt {E_damage} damage to {P.name} (Player defended)")

                elif action == "3":  # Player tried to dodge
                    if random.uniform(0, 1) < P.Dodge:
                        print(f"{P.name} successfully dodged the attack from {E.name}!")
                        continue  # Skip enemy attack if dodge is successful
                    else:
                        E_damage = int(ATK2)  # Enemy attack, dodge failed
                        print(f"{P.name} tried to dodge but failed!")

                else:  # Player chose to attack or other, enemy attacks normally
                    E_damage = int(ATK2)  # Enemy attack, ignore defense

                # Deduct player health
                P.hp -= E_damage
                print(f"{E.name} dealt {E_damage} damage to {P.name}")
                if P.hp <= 0:
                    print(f"{P.name} has fallen. {E.name} wins!")
                    break

        else:  # Enemy attacks first (ambush scenario)
            print(f"{P.name} was ambushed by the monster!!!!")
            print("\n*** Enemy's Turn ***")
            crit_rate = random.uniform(0, 1)  # Critical hit rate
            ATK2 = E.ATK * 2 if E.crit > crit_rate else E.ATK  # Enemy critical attack

            # Enemy attacks first
            action = "2"  # Default defend action for first attack, if enemy ambushed
            DEF1 = P.DEF  # Player defense
            if DEF1 >= ATK2:
                E_damage = 0  # If defense is higher than attack, no damage
            else:
                E_damage = ATK2 - DEF1  # Calculate damage if attack > defense
            print(f"{E.name} dealt {E_damage} damage to {P.name} (Ambush)")

            P.hp -= E_damage
            if P.hp <= 0:
                print(f"{P.name} has fallen. {E.name} wins!")
                break

            x = 2  # From next turn, the player goes first

    print("**" * 22)




# ##################Initialization##################
def init_player(name):  # Initialize character
    lv = 1
    hp = 100
    ATK = 10
    DEF = 5
    exp = 0
    EXP = 10
    ptr = 4
    luck = 80
    P = Character(name, lv, hp, hp, ATK, DEF, exp, EXP, ptr, luck)
    return P
