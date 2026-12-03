import random
PLAYER_BATK = 1
PLAYER_MATK = 2
PLAYER_DEF = 3
PLAYER_MED = 4
PLAYER_HEAL = 5
PLAYER_MANA = 6

BOSS_ATK = 0
BOSS_NUKE = 1
BOSS_CLEANSE = 2
BOSS_SHIELD = 3
class Character:
    HP : int
    MP : int
    atk : int
    defence : int
    buffs : []
    def apply_buffs(self):
        for buff in self.buffs:
            buff.apply(self.HP, self.MP, self.atk, self.defence)
class Buff:
    turns : 3
    name:"undefined"
    def apply(self, character:Character):
        return NotImplemented
class Player(Character):
    def __init__(self):
        self.HP = 100
        self.MP = 100
        self.atk = 30
        self.defence = 20
        self.buffs = []
        self.player_action = None
    def choose_action(self):
        print("CHOOSE AN ACTION:\n" + 
              "1) ATK(PHYS)\n" +
              "2) ATK(MAGIC)\n" +
              "3) DEFEND\n" +
              "4) MEDITATE\n" + 
              "5) HEAL\n" + 
              "6) RECOVER_MANA\n")
        action = None
        while True:
            try:
                action = int(input("Choose an action [1-6]: "))
            except:
                print("Invalid command!")
                continue
            if not(action >= 1 and action <= 6):
                print("Invalid command!")
            else:
                break
        self.player_action = action

    def print_player(self):
        print("HP ===> " + str(self.HP))
        print("MP ===> " + str(self.MP))
        print("BUFFS => ", end="")
        if len(self.buffs) == 0:
            print("None")
        else:
            print("")
            for buff in self.buffs:
                print("\t" + buff.name + " for " + str(buff.turns) + " turns") 
    pass

class Boss(Character):
    boss_action = None
    def __init__(self):
        self.HP = 200
        self.MP = 150
        self.atk = 35
        self.defence = 25
        self.heals_left = 5
    def choose_action(self, player:Player):
        if player.player_action == PLAYER_DEF:
            if self.HP < 100:
                if self.heals_left > 0:
                    self.boss_action = BOSS_CLEANSE
                else:
                    self.boss_action = BOSS_ATK
            else:
                self.boss_action = BOSS_ATK

        if player.player_action == PLAYER_HEAL or player.player_action == PLAYER_MANA or player.player_action == PLAYER_MED:
            if self.HP < 100:
                if self.heals_left > 3:
                    self.boss_action = BOSS_CLEANSE
                elif self.heals_left > 0:
                    if player.HP < 0:
                        self.boss_action = BOSS_CLEANSE
                    else:
                        self.boss_action = BOSS_NUKE
            else:
                if self.MP < 75:
                    self.boss_action = BOSS_ATK
                else:
                    self.boss_action = BOSS_NUKE

        if player.player_action == PLAYER_MATK:
            if self.MP < 75:
                if self.heals_left > 3:
                    if self.HP < 100:
                        if player.HP < 50:
                            self.boss_action = BOSS_SHIELD
                        else:
                            self.boss_action = BOSS_CLEANSE
                    else:
                        self.boss_action = BOSS_ATK
                elif self.heals_left > 0:
                    if self.HP < 100:
                        if player.HP < 50:
                            self.boss_action = BOSS_ATK
                        else:
                            self.boss_action = BOSS_CLEANSE
                    else:
                        self.boss_action = BOSS_ATK
                else:
                    if self.HP < 100:
                        if player.HP < 50:
                            self.boss_action = BOSS_ATK
                        else:
                            self.boss_action = BOSS_SHIELD
                    else:
                        self.boss_action = BOSS_SHIELD
            else:
                if self.heals_left > 3:
                    if self.HP < 100:
                        self.boss_action = BOSS_CLEANSE
                    else:
                        self.boss_action = BOSS_NUKE
                elif self.heals_left > 0:
                    if self.HP < 100:
                        if player.HP < 50:
                            self.boss_action = BOSS_NUKE
                        else:
                            self.boss_action = BOSS_CLEANSE
                    else:
                        self.boss_action = BOSS_NUKE
                else:
                    if self.HP < 100:
                        self.boss_action = BOSS_SHIELD
                    else:
                        if player.HP < 50:
                            self.boss_action = BOSS_NUKE
                        else:
                            self.boss_action = BOSS_SHIELD

        if player.player_action == PLAYER_BATK:
            if self.heals_left > 3:
                if self.HP < 100:
                    self.boss_action = BOSS_CLEANSE
                else:
                    if self.MP < 75:
                        self.boss_action = BOSS_ATK
                    else:
                        if player.HP < 50:
                            self.boss_action = BOSS_NUKE
                        else:
                            self.boss_action = BOSS_ATK
            elif self.heals_left > 0:
                if self.HP < 100:
                    self.boss_action = BOSS_CLEANSE
                else:
                    if self.MP < 75:
                        self.boss_action = BOSS_SHIELD
                    else:
                        self.boss_action = BOSS_CLEANSE
            else:
                if self.MP < 75:
                    self.boss_action = BOSS_SHIELD
                else:
                    if player.HP < 50:
                        self.boss_action = BOSS_NUKE
                    else:
                        self.boss_action = BOSS_SHIELD 
            
    def print_boss(self):
        print("------BOSS------")
        print("HP ---> " + str(self.HP))
        print("MP ---> " + str(self.MP))
        print("----------------")
    pass

class BuffAttack(Buff):
    def __init__(self):
        self.name = "AttackUP"
        self.turns = 3
        self.atk_buf = 10
        self.applied = False
    def apply(self, character:Character):
        if self.turns == 0:
            character.atk -= self.atk_buf
            return -1
        if not self.applied:
            character.atk += self.atk_buf
            self.applied = True
        self.turns -= 1
        return 0

class BuffDefence(Buff):
    def __init__(self):
        self.name = "DefenceUP"
        self.turns = 3
        self.def_buf = 5
        self.applied = False
    def apply(self, character:Character):
        if self.turns == 0:
            character.defence -= self.def_buf
            return -1
        if not self.applied:
            character.defence += self.def_buf
            self.applied = True
        self.turns -= 1
        return 0

def resolve_turn(player:Player, boss:Boss):
    for buff in player.buffs:
        buff.apply(player)
    player_defend = False
    boss_shielded = False
    player_damage = 0
    boss_damage = 0
    if player.player_action == PLAYER_BATK:
        player_damage = player.atk
    if player.player_action == PLAYER_MATK:
        player_damage = player.atk * 1.5
        player.MP -= 10
    if player.player_action == PLAYER_MANA:
        player.MP += 20
    if player.player_action == PLAYER_HEAL:
        player.HP += 40
    if player.player_action == PLAYER_MED:
        player.buffs.append(BuffDefence())
        player.buffs.append(BuffAttack())
    if player.player_action == PLAYER_DEF:
        player_defend = True

    if boss.boss_action == BOSS_ATK:
        boss_damage = boss.atk
    if boss.boss_action == BOSS_NUKE:
        boss_damage = 2*boss.atk
        boss.MP -= 50
        pass
    if boss.boss_action == BOSS_CLEANSE:
        player.HP += 20
        player.MP += 10
        pass
    if boss.boss_action == BOSS_SHIELD:
        boss_shielded = True 
    boss.HP -= int(player_damage * (0.7 if boss_shielded else 1) - boss.defence)
    if boss.HP < 0:
        print("You win!")
        exit(0)
    player.HP -= int(boss_damage - player.defence * (1.5 if player_defend else 1)) 
    if player.HP < 0:
        print("You lose:(")
        exit(0)
    
def main():
    player = Player()
    boss = Boss()
    while True:
        boss.print_boss()
        player.print_player()
        player.choose_action()
        boss.choose_action(player)
        print("\033[H\033[J", end="")
        resolve_turn(player, boss)



if __name__ == '__main__':
    main()