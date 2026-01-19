import random

boost_list = {0:1,1:1.5,2:2,3:2.5,4:3,5:3.5,6:4,-1:0.67,-2:0.5,-3:0.4,-4:0.33,-5:0.29,-6:0.25}
move1,move2 = None,None
pokemon1,pokemon2 = None,None

    
class pokemon:
    
    @classmethod
    def init(cls, name,type, static_hp,static_atk,static_dfn,static_spa,static_spd,static_speed,hp,atk,dfn,spa,spd,speed,movelist):
        cls.name = name
        cls.static_hp = static_hp
        cls.type = type
        cls.static_atk = static_atk
        cls.static_dfn = static_dfn
        cls.static_spa = static_spa
        cls.static_spd = static_spd
        cls.static_speed = static_speed

        cls.speed = speed
        cls.hp = hp
        cls.atk = atk
        cls.dfn = dfn
        cls.spa = spa
        cls.spd = spd
        
        cls.movelist = movelist
        cls.status1 = " "
        cls.status2 = " "
        cls.atk_stage,cls.dfn_stage,cls.spa_stage,cls.spd_stage,cls.speed_stage = 0,0,0,0,0

    def __init__(self):
        self.moves = {}
        for i in range(4):
            self.moves.update({i+1:self.movelist[i]()})
        
    
class pokemoves:

    class damage_moves:

        @classmethod
        def init(cls, name,type, power,category,accuracy,recoil,static_pp,pp):

            cls.name = name
            cls.type = type
            cls.power = power
            cls.category = category
            cls.accuracy = accuracy
            cls.recoil = recoil
            cls.pp = pp
            cls.static_pp = static_pp

    class twoturn_damage_moves:

        @classmethod
        def init(cls, name,type, power,category,accuracy,recoil,comment,static_pp,pp):

            cls.name = name
            cls.type = type
            cls.power = power
            cls.category = category
            cls.accuracy = accuracy
            cls.recoil = recoil
            cls.comment = comment
            cls.pp = pp
            cls.static_pp = static_pp


    class statboost_moves:

        chance = 100

        @classmethod
        def init(cls,name,accuracy,stat,boost,target,static_pp,pp):

            cls.name = name
            cls.accuracy = accuracy
            cls.stat = stat
            cls.boost = boost
            cls.target = target
            cls.pp = pp
            cls.static_pp = static_pp

    class damage_statboost_moves:
        
        @classmethod
        def init(cls,name,type,power,category,accuracy,recoil,stat,boost,target,static_pp,pp,chance):

            cls.name = name
            cls.type = type
            cls.power = power
            cls.category = category
            cls.accuracy = accuracy
            cls.recoil = recoil
            cls.stat = stat
            cls.boost = boost
            cls.target = target
            cls.static_pp = static_pp
            cls.pp = pp
            cls.chance = chance

    class duration_damage_moves:

        static_duration = random.randint(2,3)
        duration = static_duration

        @classmethod
        def init(cls, name,type, power,category,accuracy,recoil,static_pp,pp):

            cls.name = name
            cls.type = type
            cls.power = power
            cls.category = category
            cls.accuracy = accuracy
            cls.recoil = recoil
            cls.pp = pp
            cls.static_pp = static_pp


    class status_moves:

        chance = 100

        @classmethod
        def init(cls,name,type,accuracy,effect,comment,static_pp,pp):

            cls.name = name
            cls.accuracy = accuracy
            cls.effect = effect
            cls.comment = comment
            cls.static_pp = static_pp
            cls.pp = pp
            cls.type = type
            
            
    class damage_status_moves:

        @classmethod
        def init(cls,name,type,power,category,accuracy,effect,comment,chance,static_pp,pp,recoil):
            
            cls.name = name
            cls.type = type
            cls.power = power
            cls.category = category
            cls.accuracy = accuracy
            cls.comment = comment
            cls.static_pp = static_pp
            cls.pp = pp
            cls.effect = effect
            cls.chance = chance
            cls.recoil = recoil
            
            
turns = ["poke1", "poke2"]
damage = float


#fire
class move_flamethrower(pokemoves.damage_status_moves):
    pass
move_flamethrower.init("Flamethrower",'fire', 90,'spe',100,'BRN','was burned!',10,15,15,0)

class move_fireblast(pokemoves.damage_status_moves):
    pass
move_fireblast.init("Fire Blast",'fire', 120,'spe',80,'BRN','was burned!',10,5,5,0)

class move_firepunch(pokemoves.damage_status_moves):
    pass
move_firepunch.init("Fire Punch",'fire',75,'phy',100,'BRN','was burned!',10,15,15,0)


#flying
class move_fly(pokemoves.twoturn_damage_moves):
    pass
move_fly.init("Fly",'flying', 90,'phy',95,0,'flew up high!',30,30)       


#dragon
class move_dragonclaw(pokemoves.damage_moves):
    pass
move_dragonclaw.init("Dragon Claw",'dragon', 80,'phy',100,0,15,15)

class move_outrage(pokemoves.duration_damage_moves):
    pass
move_outrage.init("Outrage",'dragon',120,'phy',100,0,10,10)

#electric
class move_thunderbolt(pokemoves.damage_status_moves):
    pass
move_thunderbolt.init("Thunderbolt",'electric',90,'spe',100,'PAR','is paralysed!\nIt may be unable to move.',10,15,15,0)

class move_volttackle(pokemoves.damage_moves):
    pass
move_volttackle.init("Volt Tackle",'electric',120,'phy',100,0.33,15,15)

#water
class move_surf(pokemoves.damage_moves):
    pass
move_surf.init("Surf",'water', 90,'spe',100,0,15,15)

class move_hydropump(pokemoves.damage_moves):
    pass
move_hydropump.init("Hydro Pump",'water', 120,'spe',80,0,5,5)      


#normal
class move_bodyslam(pokemoves.damage_status_moves):
    pass
move_bodyslam.init("Body Slam",'normal', 85,'phy',100,'PAR','is paralysed!\nIt may be unable to move.',30,15,15,0)

class move_takedown(pokemoves.damage_moves):
    pass
move_takedown.init("Take Down",'normal', 90,'phy',85,0.25,20,20)


#grass
class move_razorleaf(pokemoves.damage_moves):
    pass
move_razorleaf.init("Razor Leaf",'grass', 55,'phy',95,0,25,25)

class move_leafstorm(pokemoves.damage_statboost_moves):
    pass
move_leafstorm.init("Leaf Storm",'grass',130, 'spe',90,0,'spa',[0,0,0,-2,0,0],'self',5,5,100)

class move_energyball(pokemoves.damage_statboost_moves):
    pass
move_energyball.init("Energy Ball",'grass',90,'spe',100,0,"spd",[0,0,0,0,-1,0],"opponent",10,10,10)


#dark
class move_bite(pokemoves.damage_moves):
    pass
move_bite.init("Bite",'dark', 60,'phy',100,0,25,25)

class move_crunch(pokemoves.damage_statboost_moves):
    pass
move_crunch.init("Crunch",'dark', 80,'phy',100,0,"dfn",[0,0,-1,0,0,0],"opponent",15,15,20)


#poison
class move_sludgebomb(pokemoves.damage_status_moves):
    pass
move_sludgebomb.init("Sludge Bomb", 'poison', 90,'spe',100,'PSN','was poisoned.',30,10,10,0)

class move_toxic(pokemoves.status_moves):
    pass
move_toxic.init("Toxic",'poison',90,'PSN','was poisoned.',10,10)


#ghost
class move_shadowball(pokemoves.damage_statboost_moves):
    pass
move_shadowball.init("Shadow Ball", 'ghost', 80,'spe',100,0,"spd",[0,0,0,0,-1,0],"opponent",15,15,20)


#psychic
class move_psychic(pokemoves.damage_statboost_moves):
    pass
move_psychic.init("Psychic", 'psychic', 90,'spe',100,0,"spd",[0,0,0,0,-1,0],"opponent",10,10,10)


#fairy
class move_dazzlinggleam(pokemoves.damage_moves):
    pass
move_dazzlinggleam.init("Dazzling Gleam", 'fairy', 80,'spe',100,0,10,10)

class move_moonblast(pokemoves.damage_statboost_moves):
    pass
move_moonblast.init("Moonblast",'fairy',95,'spe',100,0,"spa",[0,0,0,-1,0,0],"opponent",15,15,30)


#fighting
class move_focusblast(pokemoves.damage_statboost_moves):
    pass
move_focusblast.init("Focus Blast",'fighting',120,'spe',70,0,"spd",[0,0,0,-1,0,0],"opponent",5,5,10)

class move_hammerarm(pokemoves.damage_statboost_moves):
    pass
move_hammerarm.init("Hammer Arm",'fighting',100,'phy',90,0,'speed',[0,0,0,0,0,-1],'self',10,10,100)


#ground
class move_earthquake(pokemoves.damage_moves):
    pass
move_earthquake.init("Earthquake",'ground',100,'phy',100,0,10,10)


#rock
class move_stoneedge(pokemoves.damage_moves):
    pass
move_stoneedge.init("Stone Edge",'rock',120,'phy',80,0,5,5)


#steel
class move_ironhead(pokemoves.damage_moves):
    pass
move_ironhead.init("Iron Head",'steel',80,'phy',100,0,15,15)

class move_irontail(pokemoves.damage_moves):
    pass
move_irontail.init("Iron Tail",'steel',100,'phy',75,0,15,15)

#ice
class move_icebeam(pokemoves.damage_status_moves):
    pass
move_icebeam.init("Ice Beam",'ice',90,'spe',100,'FRZ','was frozen solid',10,10,10,0)


#statboost
class move_howl(pokemoves.statboost_moves):
    pass
move_howl.init("Howl",100,"atk",[0,1,0,0,0,0],'self',40,40)

class move_agility(pokemoves.statboost_moves):
    pass
move_agility.init("Agility",100,"speed",[0,0,0,0,0,2],'self',30,30)

class move_cosmicpower(pokemoves.statboost_moves):
    pass
move_cosmicpower.init("Cosmic Power",100,"dfn/spd",[0,0,1,0,1,0],'self',20,20)

class move_moonlight(pokemoves.statboost_moves):
    pass
move_moonlight.init("Moonlight",100,"hp",[0.5,0,0,0,0,0],'self',5,5)

class move_synthesis(pokemoves.statboost_moves):
    pass
move_synthesis.init("Synthesis",100,"hp",[0.5,0,0,0,0,0],'self',5,5)

class move_dragondance(pokemoves.statboost_moves):
    pass
move_dragondance.init("Dragon Dance",100,"atk/speed",[0,1,0,0,0,1],'self',20,20)

class move_rest(pokemoves.statboost_moves):
    pass
move_rest.init("Rest",100,"hp",[1,0,0,0,0,0],'self',10,10)


#charizard
class pokemon_charizard(pokemon):
    pass
pokemon_charizard.init("Charizard",'fire/flying',266,155,144,200,157,184,266,155,144,200,157,184,[move_flamethrower, move_fly,  move_dragonclaw, move_fireblast])

#blastoise
class pokemon_blastoise(pokemon):
    pass
pokemon_blastoise.init("Blastoise",'water',268,153,184,157,193,144,268,153,184,157,193,144,[move_surf, move_bodyslam, move_hydropump, move_bite])

#venusaur
class pokemon_venusaur(pokemon):
    pass
pokemon_venusaur.init("Venusaur",'grass/poison',270,152,153,184,184,148,270,152,153,184,184,148,[move_synthesis, move_takedown, move_leafstorm, move_crunch])

#gengar
class pokemon_gengar(pokemon):
    pass
pokemon_gengar.init("Gengar",'ghost/poison',230,121,112,238,139,202,230,121,112,238,139,202,[move_sludgebomb, move_shadowball, move_psychic, move_dazzlinggleam])

#alakazam
class pokemon_alakazam(pokemon):
    pass
pokemon_alakazam.init("Alakazam",'psychic',220,94,85,247,175,220,220,94,85,247,175,220,[move_psychic, move_shadowball, move_focusblast, move_energyball])

#rhydon
class pokemon_rhydon(pokemon):
    pass
pokemon_rhydon.init("Rhydon",'ground/rock',320,238,220,85,85,76,320,238,220,85,85,76,[move_earthquake, move_stoneedge, move_howl, move_hammerarm])

#raichu
class pokemon_raichu(pokemon):
    pass
pokemon_raichu.init("Raichu",'electric',230,166,103,166,148,202,230,166,103,166,148,202,[move_thunderbolt, move_agility, move_volttackle, move_irontail])

#clefable
class pokemon_clefable(pokemon):
    pass
pokemon_clefable.init("Clefable",'fairy',300,130,135,175,166,112,300,130,135,175,166,112,[move_moonblast, move_cosmicpower, move_toxic, move_moonlight])

#dragonite
class pokemon_dragonite(pokemon):
    pass
pokemon_dragonite.init("Dragonite",'dragon/flying',292,245,175,184,184,148,292,245,175,184,184,148,[move_dragondance, move_fly, move_outrage, move_ironhead])

#lapras
class pokemon_lapras(pokemon):
    pass
pokemon_lapras.init("Lapras",'water/ice',370,157,148,157,175,112,370,157,148,157,175,112,[move_icebeam, move_surf, move_bodyslam, move_rest])


pokelist = {1: pokemon_charizard, 2: pokemon_blastoise, 3: pokemon_venusaur, 6: pokemon_gengar, 5: pokemon_rhydon, 4: pokemon_alakazam,7:pokemon_raichu,8:pokemon_clefable,9:pokemon_dragonite,10:pokemon_lapras}



typebonus = float
stab = float
acclist = list()
chancelist = list()
for h in range(100):
    acclist.append('no')

for f in range(100):
    chancelist.append('no')


def checkfield(move):
    if isinstance(move,pokemoves.twoturn_damage_moves):
        return (move.static_pp%move.pp)%2 == 0
    else:
        return True

def status(move,defender):

    if move.effect == "confusion":
        if chancecheck(move):
            if defender.status2 == " ":
                defender.status2 = move.effect
                print(defender.name,move.comment)
                defender.status_length2 = random.randint(2,5)

            else:
                print("\n{0} is already confused.\nThe move failed!".format(defender.name))

    elif move.effect in ('PAR','FRZ','BRN','PSN','SLP'):
        if chancecheck(move):
            if (defender.status1 == " ") and (defender.type == 'grass' and "Powder" in move.name) == False and (defender.type in ('poison','steel') and move.effect == 'PSN') == False and (move.type in defender.type) == False: 
                defender.status1 = move.effect
                print(defender.name,move.comment)
                if move.effect == 'FRZ':
                    defender.status_length1 = random.randint(2,6)
                elif move.effect == 'BRN':
                    defender.atk = defender.atk/2
                elif move.effect == 'PAR':
                    defender.speed -= 0.75 * defender.speed
                elif move.effect == 'SLP':
                    defender.status_length1 = random.randint(2,8) 

            else:
                if isinstance(move,pokemoves.status_moves):
                    print("\nThe move failed!")

def parafreep_check(pokemon):

    if pokemon.status1 == 'PAR':
        if random.randint(1,4) == 1:
            print("\n{0} is paralysed.\nIt can't move!".format(pokemon.name))
            return True
        else:
            return False

    elif pokemon.status1 == 'FRZ':
        pokemon.status_length1 -= 1
        if pokemon.status_length1 == 0:
            print("\n{0} thawed out!".format(pokemon.name))
            pokemon.status1 = " "
            return False
        else:
            print("\n{0} is frozen.\nIt can't move!".format(pokemon.name))
            return True
    elif pokemon.status1 == 'SLP':
        pokemon.status_length1 -= 1
        if pokemon.status_length1 == 0:
            print("\n{0} woke up!".format(pokemon.name))
            pokemon.status1 = " "
            return False
        else:
            print("\n{0} is fast asleep.".format(pokemon.name))
            return True
    else:
        return False

def confusion_check(pokemon):

    if pokemon.status2 == "confusion":
        pokemon.status_length2 -= 1
        if pokemon.status_length2 == 0:
            print("\n{0} snapped out of confusion!".format(pokemon.name))
            pokemon.status2 = " "
            return False

        else:
            if random.randint(1,2) == 1:
                print("\n{0} hurt itself in its confusion.".format(pokemon.name))
                pokemon.hp -= 40
                return True
            else:
                return False
    else:
        return False

def poisonburn_check(pokemon):

    if pokemon.status1 in ('PSN','BRN'):
        pokemon.hp -= round(0.125 * pokemon.static_hp)
        if pokemon.status1 == 'BRN':
            print("\n{0} was hurt by its burn.".format(pokemon.name))
        elif pokemon.status1 =='PSN':
            print("\n{0} was hurt by poison.".format(pokemon.name))
        printHP(pokemon)
        

def attack(attacker,move,defender):

    global stab
    global typebonus
    
    if isinstance(move,pokemoves.twoturn_damage_moves) and (move.static_pp%move.pp)%2 == 0:
        print()
        print(attacker.name,move.comment)
        
    else:
        try:
            stabcheck(attacker,move)
            typecheck(move,defender)
            if move.category == 'phy':
                if attacker.status1 != 'BRN':
                    a = attacker.atk
                else:
                    a = attacker.burn_atk
                d = defender.dfn
            else:
                a = attacker.spa
                d = defender.spd
                                    
            damage = round((((42*move.power*(a/d))/50)+2)*stab*typebonus)
            self_damage = round(damage * move.recoil)
            defender.hp -= damage
            attacker.hp -= self_damage
            print("\n{0} used {1}".format(attacker.name, move.name))
                            
            if typebonus == 2 or typebonus == 4:
                print("\nIt's super effective!")
            elif typebonus == 0.5 or typebonus == 0.25:
                print("\nIt's not very effective...")

            if self_damage != 0:
                print("\n{0} was hurt by recoil.".format(attacker.name))
                            
        except:
            print("\n{0} used {1}".format(attacker.name, move.name))
            print("\nThe move had no effect.")



def statboost(attacker,move,defender):
    if chancecheck(move):
        if move.target == "self":
            if move.name == "Rest":
                if attacker.hp < attacker.static_hp:
                    attacker.status1 = 'SLP'
                    print("\n{0} fell asleep.".format(attacker.name))
                    attacker.status_length1 = 3
                    attacker.hp = attacker.static_hp
                    print("\n{0} regained health!".format(attacker.name))
                    print()
                    printHP(attacker)

                else:
                    print("\nThe move failed!")
                    
            elif "hp" in move.stat:
                if attacker.hp <= attacker.static_hp - (move.boost[0] * attacker.static_hp):
                    attacker.hp += round(move.boost[0] * attacker.static_hp)
                else:
                    attacker.hp = attacker.static_hp
                print("\n{0} regained health!".format(attacker.name))
                print()
                printHP(attacker)
                
            if "atk" in move.stat:
                if attacker.atk_stage < 6 and attacker.atk_stage > -6:
                    attacker.atk_stage += move.boost[1]
                    attacker.atk = attacker.static_atk * boost_list[attacker.atk_stage]
                    if move.boost[1]== 1:
                        print("\n{0}'s attack rose!".format(attacker.name))
                    elif move.boost[1] == 2:
                        print("\n{0}'s attack rose sharply!".format(attacker.name))
                    elif move.boost[1] == -1:
                        print("\n{0}'s attack fell!".format(attacker.name))
                    elif move.boost[1] == -2:
                        print("\n{0}'s attack fell harshly!".format(attacker.name))

                elif attacker.atk_stage >= 6:
                    print("\n{0}'s attack won't go higher!".format(attacker.name))
                else:
                    print("\n{0}'s attack won't go lower!".format(attacker.name))

            if "dfn" in move.stat:
                if attacker.dfn_stage < 6 and attacker.dfn_stage > -6:
                    attacker.dfn_stage += move.boost[2]
                    attacker.dfn = attacker.static_dfn * boost_list[attacker.dfn_stage]
                    if move.boost[2] == 1:
                        print("\n{0}'s defense rose!".format(attacker.name))
                    elif move.boost[2] == 2:
                        print("\n{0}'s defense rose sharply!".format(attacker.name))
                    elif move.boost[2] == -1:
                        print("\n{0}'s defense fell!".format(attacker.name))
                    elif move.boost[2] == -2:
                        print("\n{0}'s defense fell harshly!".format(attacker.name))

                elif attacker.dfn_stage >= 6:
                    print("\n{0}'s defense won't go higher!".format(attacker.name))
                else:
                    print("\n{0}'s defense won't go lower!".format(attacker.name))

            if "spa" in move.stat:
                if attacker.spa_stage < 6 and attacker.spa_stage > -6:
                    attacker.spa_stage += move.boost[3]
                    attacker.spa = attacker.static_spa * boost_list[attacker.spa_stage]
                    if move.boost[3] == 1:
                        print("\n{0}'s special attack rose!".format(attacker.name))
                    elif move.boost[3] == 2:
                        print("\n{0}'s special attack rose sharply!".format(attacker.name))
                    elif move.boost[3] == -1:
                        print("\n{0}'s special attack fell!".format(attacker.name))
                    elif move.boost[3] == -2:
                        print("\n{0}'s special attack fell harshly!".format(attacker.name))

                elif attacker.spa_stage >= 6:
                    print("\n{0}'s special attack won't go higher!".format(attacker.name))
                else:
                    print("\n{0}'s special attack won't go lower!".format(attacker.name))

            if "spd" in move.stat:
                if attacker.spd_stage < 6 and attacker.spd_stage > -6:
                    attacker.spd_stage += move.boost[4]
                    attacker.spd = attacker.static_spd * boost_list[attacker.spd_stage]
                    if move.boost[4] == 1:
                        print("\n{0}'s special defense rose!".format(attacker.name))
                    elif move.boost[4] == 2:
                        print("\n{0}'s special defense rose sharply!".format(attacker.name))
                    elif move.boost[4] == -1:
                        print("\n{0}'s special defense fell!".format(attacker.name))
                    elif move.boost[4] == -2:
                        print("\n{0}'s special defense fell harshly!".format(attacker.name))

                elif attacker.spd_stage >= 6:
                    print("\n{0}'s special defense won't go higher!".format(attacker.name))
                else:
                    print("\n{0}'s special defense won't go lower!".format(attacker.name))

            if "speed" in move.stat:
                if attacker.speed_stage < 6 and attacker.speed_stage > -6:
                    attacker.speed_stage += move.boost[5]
                    attacker.speed = attacker.static_speed * boost_list[attacker.speed_stage]
                    if move.boost[5] == 1:
                        print("\n{0}'s speed rose!".format(attacker.name))
                    elif move.boost[5] == 2:
                        print("\n{0}'s speed rose sharply!".format(attacker.name))
                    elif move.boost[5] == -1:
                        print("\n{0}'s speed fell!".format(attacker.name))
                    elif move.boost[5] == -2:
                        print("\n{0}'s speed fell harshly!".format(attacker.name))

                elif attacker.speed_stage >= 6:
                    print("\n{0}'s speed won't go higher!".format(attacker.name))
                else:
                    print("\n{0}'s speed won't go lower!".format(attacker.name))


        else:

            if "hp" in move.stat:
                if defender.hp <= move.boost[0] * defender.static_hp:
                    defender.hp += round(move.boost[0] * defender.static_hp)
                else:
                    defender.hp = defender.static_hp
                print("\n{0} regained health!".format(defender.name))
                print()
                printHP(defender)

            
            if "atk" in move.stat:
                if defender.atk_stage < 6 and defender.atk_stage > -6:
                    defender.atk_stage += move.boost[1]
                    defender.atk = defender.static_atk * boost_list[defender.atk_stage]
                    if move.boost[1] == 1:
                        print("\n{0}'s attack rose!".format(defender.name))
                    elif move.boost[1] == 2:
                        print("\n{0}'s attack rose sharply!".format(defender.name))
                    elif move.boost[1] == -1:
                        print("\n{0}'s attack fell!".format(defender.name))
                    elif move.boost[1] == -2:
                        print("\n{0}'s attack fell harshly!".format(defender.name))

                elif defender.atk_stage >= 6:
                    print("\n{0}'s attack won't go higher!".format(defender.name))
                else:
                    print("\n{0}'s attack won't go lower!".format(defender.name))

            if "dfn" in move.stat:
                if defender.dfn_stage < 6 and defender.dfn_stage > -6:
                    defender.dfn_stage += move.boost[2]
                    defender.dfn = defender.static_dfn * boost_list[defender.dfn_stage]
                    if move.boost[2] == 1:
                        print("\n{0}'s defense rose!".format(defender.name))
                    elif move.boost[2] == 2:
                        print("\n{0}'s defense rose sharply!".format(defender.name))
                    elif move.boost[2] == -1:
                        print("\n{0}'s defense fell!".format(defender.name))
                    elif move.boost[2] == -2:
                        print("\n{0}'s defense fell harshly!".format(defender.name))

                elif defender.dfn_stage >= 6:
                    print("\n{0}'s defense won't go higher!".format(defender.name))
                else:
                    print("\n{0}'s defense won't go lower!".format(defender.name))

            if "spa" in move.stat:
                if defender.spa_stage < 6 and defender.spa_stage > -6:
                    defender.spa_stage += move.boost[3]
                    defender.spa = defender.static_spa * boost_list[defender.spa_stage]
                    if move.boost[3] == 1:
                        print("\n{0}'s special attack rose!".format(defender.name))
                    elif move.boost[3] == 2:
                        print("\n{0}'s special attack rose sharply!".format(defender.name))
                    elif move.boost[3] == -1:
                        print("\n{0}'s special attack fell!".format(defender.name))
                    elif move.boost[3] == -2:
                        print("\n{0}'s special attack fell harshly!".format(defender.name))

                elif defender.spa_stage >= 6:
                    print("\n{0}'s special attack won't go higher!".format(defender.name))
                else:
                    print("\n{0}'s special attack won't go lower!".format(defender.name))

            if "spd" in move.stat:
                if defender.spd_stage < 6 and defender.spd_stage > -6:
                    defender.spd_stage += move.boost[4]
                    defender.spd = defender.static_spd * boost_list[defender.spd_stage]
                    if move.boost[4] == 1:
                        print("\n{0}'s special defense rose!".format(defender.name))
                    elif move.boost[4] == 2:
                        print("\n{0}'s special defense rose sharply!".format(defender.name))
                    elif move.boost[4] == -1:
                        print("\n{0}'s special defense fell!".format(defender.name))
                    elif move.boost[4] == -2:
                        print("\n{0}'s special defense fell harshly!".format(defender.name))

                elif defender.spd_stage >= 6:
                    print("\n{0}'s special defense won't go higher!".format(defender.name))
                else:
                    print("\n{0}'s special defense won't go lower!".format(defender.name))

            if "speed" in move.stat:
                if defender.speed_stage < 6 and defender.speed_stage > -6:
                    defender.speed_stage += move.boost[5]
                    defender.speed = defender.static_speed * boost_list[defender.speed_stage]
                    if move.boost[5] == 1:
                        print("\n{0}'s speed rose!".format(defender.name))
                    elif move.boost[5] == 2:
                        print("\n{0}'s speed rose sharply!".format(defender.name))
                    elif move.boost[5] == -1:
                        print("\n{0}'s speed fell!".format(defender.name))
                    elif move.boost[5] == -2:
                        print("\n{0}'s speed fell harshly!".format(defender.name))

                elif defender.speed_stage >= 6:
                    print("\n{0}'s speed won't go higher!".format(defender.name))
                else:
                    print("\n{0}'s speed won't go lower!".format(defender.name))




def accuracycheck(move):
    
    global acclist
    
    acclist = list(map(lambda x : "no",acclist))

    for j in range(move.accuracy):
        acclist[j] = 'yes'

    return random.choice(acclist) == 'yes'

def chancecheck(move):
    
    global chancelist

    chancelist = list(map(lambda y : "no",chancelist))

    for k in range(move.chance):
        chancelist[k] = 'yes'

    return random.choice(chancelist) == 'yes'

def stabcheck(pokemon,move):

    global stab
    
    if move.type in pokemon.type:
        stab = 1.5
    else:
        stab = 1

def typecheck(attacker,defender):

    global typebonus
    typebonus = 1

    if attacker.type == 'normal':

        
        if 'rock' in defender.type:
            typebonus = typebonus/2
        if 'ghost' in defender.type:
            raise Exception
        if 'steel' in defender.type:
            typebonus = typebonus/2
        

    elif attacker.type == 'fighting':

        if 'normal' in defender.type:
            typebonus = typebonus*2
        if 'flying' in defender.type:
            typebonus = typebonus/2
        if 'poison' in defender.type:
            typebonus = typebonus/2
        if 'rock' in defender.type:
            typebonus = typebonus*2
        if 'bug' in defender.type:
            typebonus = typebonus/2
        if 'ghost' in defender.type:
            raise Exception
        if 'steel' in defender.type:
            typebonus = typebonus*2
        if 'psychic' in defender.type:
            typebonus = typebonus/2
        if 'ice' in defender.type:
            typebonus = typebonus*2
        if 'dark' in defender.type:
            typebonus = typebonus*2
        if 'fairy' in defender.type:
            typebonus = typebonus/2

    elif attacker.type == 'flying':

        if 'fighting' in defender.type:
            typebonus = typebonus*2
        if 'rock' in defender.type:
            typebonus = typebonus/2
        if 'bug' in defender.type:
            typebonus = typebonus/2 
        if 'steel' in defender.type:
            typebonus = typebonus/2
        if 'grass' in defender.type:
            typebonus = typebonus*2
        if 'electric' in defender.type:
            typebonus = typebonus/2

    elif attacker.type == 'poison':
        
        if 'poison' in defender.type:
            typebonus = typebonus/2
        if 'ground' in defender.type:
            typebonus = typebonus/2
        if 'rock' in defender.type:
            typebonus = typebonus/2
        if 'ghost' in defender.type:
            typebonus = typebonus/2
        if 'steel' in defender.type:
            raise Exception
        if 'grass' in defender.type:
            typebonus = typebonus*2
        if 'fairy' in defender.type:
            typebonus = typebonus*2

    elif attacker.type == 'ground':

        if defender == pokemon_gengar:
            raise Exception
        if 'flying' in defender.type:
            raise Exception
        if 'poison' in defender.type:
            typebonus = typebonus*2
        if 'rock' in defender.type:
            typebonus = typebonus*2
        if 'bug' in defender.type:
            typebonus = typebonus/2 
        if 'steel' in defender.type:
            typebonus = typebonus*2
        if 'grass' in defender.type:
            typebonus = typebonus/2
        if 'fire' in defender.type:
            typebonus = typebonus*2
        if 'electric' in defender.type:
            typebonus = typebonus*2
       
    elif attacker.type == 'rock':

        if 'fighting' in defender.type:
            typebonus = typebonus/2
        if 'flying' in defender.type:
            typebonus = typebonus*2
        if 'ground' in defender.type:
            typebonus = typebonus/2
        if 'rock' in defender.type:
            typebonus = typebonus/2
        if 'bug' in defender.type:
            typebonus = typebonus*2 
        if 'steel' in defender.type:
            typebonus = typebonus/2
        if 'fire' in defender.type:
            typebonus = typebonus*2
        if 'ice' in defender.type:
            typebonus = typebonus*2

    elif attacker.type == 'bug':

        if 'fighting' in defender.type:
            typebonus = typebonus/2
        if 'flying' in defender.type:
            typebonus = typebonus/2
        if 'poison' in defender.type:
            typebonus = typebonus/2 
        if 'ghost' in defender.type:
            typebonus = typebonus/2
        if 'steel' in defender.type:
            typebonus = typebonus/2
        if 'grass' in defender.type:
            typebonus = typebonus*2
        if 'fire' in defender.type:
            typebonus = typebonus/2
        if 'psychic' in defender.type:
            typebonus = typebonus*2
        if 'dark' in defender.type:
            typebonus = typebonus*2

    elif attacker.type == 'ghost':

        if 'normal' in defender.type:
            raise Exception
        if 'ghost' in defender.type:
            typebonus = typebonus*2
        if 'psychic' in defender.type:
            typebonus = typebonus*2
        if 'dark' in defender.type:
            typebonus = typebonus/2

    elif attacker.type == 'steel':

        if 'fighting' in defender.type:
            typebonus = typebonus/2
        if 'rock' in defender.type:
            typebonus = typebonus*2
        if 'steel' in defender.type:
            typebonus = typebonus/2
        if 'water' in defender.type:
            typebonus = typebonus/2
        if 'fire' in defender.type:
            typebonus = typebonus/2
        if 'electric' in defender.type:
            typebonus = typebonus/2
        if 'ice' in defender.type:
            typebonus = typebonus*2
        if 'fairy' in defender.type:
            typebonus = typebonus*2
        
    elif attacker.type == 'grass':
        
        if 'flying' in defender.type:
            typebonus = typebonus/2
        if 'poison' in defender.type:
            typebonus = typebonus/2
        if 'ground' in defender.type:
            typebonus = typebonus*2
        if 'rock' in defender.type:
            typebonus = typebonus*2
        if 'bug' in defender.type:
            typebonus = typebonus/2
        if 'steel' in defender.type:
            typebonus = typebonus/2
        if 'grass' in defender.type:
            typebonus = typebonus/2
        if 'water' in defender.type:
            typebonus = typebonus*2
        if 'fire' in defender.type:
            typebonus = typebonus/2
        if 'dragon' in defender.type:
            typebonus = typebonus/2
       
    elif attacker.type == 'water':

        if 'ground' in defender.type:
            typebonus = typebonus*2
        if 'rock' in defender.type:
            typebonus = typebonus*2
        if 'steel' in defender.type:
            typebonus = typebonus/2
        if 'grass' in defender.type:
            typebonus = typebonus/2
        if 'water' in defender.type:
            typebonus = typebonus/2
        if 'fire' in defender.type:
            typebonus = typebonus*2
        if 'dragon' in defender.type:
            typebonus = typebonus/2

    elif attacker.type == 'fire':

        if 'rock' in defender.type:
            typebonus = typebonus/2
        if 'bug' in defender.type:
            typebonus = typebonus*2
        if 'steel' in defender.type:
            typebonus = typebonus*2
        if 'grass' in defender.type:
            typebonus = typebonus*2
        if 'water' in defender.type:
            typebonus = typebonus/2
        if 'fire' in defender.type:
            typebonus = typebonus/2
        if 'ice' in defender.type:
            typebonus = typebonus*2
        if 'dragon' in defender.type:
            typebonus = typebonus/2

    elif attacker.type == 'electric':

        if 'flying' in defender.type:
            typebonus = typebonus*2
        if 'ground' in defender.type:
            raise Exception
        if 'grass' in defender.type:
            typebonus = typebonus/2
        if 'water' in defender.type:
            typebonus = typebonus*2
        if 'electric' in defender.type:
            typebonus = typebonus/2
        if 'dragon' in defender.type:
            typebonus = typebonus/2

    elif attacker.type == 'psychic':

        if 'fighting' in defender.type:
            typebonus = typebonus*2
        if 'poison' in defender.type:
            typebonus = typebonus*2
        if 'steel' in defender.type:
            typebonus = typebonus/2
        if 'psychic' in defender.type:
            typebonus = typebonus/2
        if 'dark' in defender.type:
            raise Exception
        
    elif attacker.type == 'ice':

        if 'flying' in defender.type:
            typebonus = typebonus*2
        if 'ground' in defender.type:
            typebonus = typebonus*2
        if 'steel' in defender.type:
            typebonus = typebonus/2
        if 'grass' in defender.type:
            typebonus = typebonus*2
        if 'water' in defender.type:
            typebonus = typebonus/2
        if 'fire' in defender.type:
            typebonus = typebonus/2
        if 'ice' in defender.type:
            typebonus = typebonus/2
        if 'dragon' in defender.type:
            typebonus = typebonus*2

    elif attacker.type == 'dragon':

        if 'steel' in defender.type:
            typebonus = typebonus/2
        if 'dragon' in defender.type:
            typebonus = typebonus*2
        if 'fairy' in defender.type:
            raise Exception

    elif attacker.type == 'dark':

        if 'fighting' in defender.type:
            typebonus = typebonus/2
        if 'ghost' in defender.type:
            typebonus = typebonus*2
        if 'psychic' in defender.type:
            typebonus = typebonus*2
        if 'dark' in defender.type:
            typebonus = typebonus/2
        if 'fairy' in defender.type:
            typebonus = typebonus/2

    else:

        if 'fighting' in defender.type:
            typebonus = typebonus*2
        if 'poison' in defender.type:
            typebonus = typebonus/2
        if 'steel' in defender.type:
            typebonus = typebonus/2
        if 'fire' in defender.type:
            typebonus = typebonus/2
        if 'dragon' in defender.type:
            typebonus = typebonus*2
        if 'dark' in defender.type:
            typebonus = typebonus*2


        
def use_move():

    global damage
    global typebonus
    global stab

    
    if turn == "poke1":

        if parafreep_check(pokemon1) == False:
            if confusion_check(pokemon1) == False:
        
                if isinstance(move1,pokemoves.statboost_moves) and move1.target == "self":
                    print("\n{0} used {1}".format(pokemon1.name,move1.name))
                    statboost(pokemon1,move1,pokemon2)
                else:
                    if checkfield(move2):
                        if isinstance(move1,pokemoves.twoturn_damage_moves) and (move1.static_pp%move1.pp)%2 == 0:
                            attack(pokemon1,move1,pokemon2)


                        else:
                                
                            if accuracycheck(move1):
                                if isinstance(move1,pokemoves.damage_moves) or isinstance(move1,pokemoves.duration_damage_moves):
                                    attack(pokemon1,move1,pokemon2)
                                    
                                elif isinstance(move1,pokemoves.statboost_moves):
                                    print("\n{0} used {1}".format(pokemon1.name,move1.name))
                                    statboost(pokemon1,move1,pokemon2)
                                    
                                elif isinstance(move1,pokemoves.damage_statboost_moves):
                                    attack(pokemon1,move1,pokemon2)
                                    statboost(pokemon1,move1,pokemon2)

                                elif isinstance(move1,pokemoves.twoturn_damage_moves):
                                    attack(pokemon1,move1,pokemon2)

                                elif isinstance(move1,pokemoves.status_moves):
                                    print("\n{0} used {1}".format(pokemon1.name,move1.name))
                                    status(move1,pokemon2)

                                elif isinstance(move1,pokemoves.damage_status_moves):
                                    attack(pokemon1,move1,pokemon2)
                                    status(move1,pokemon2)
                                
                            else:
                                print("\n{0} used {1}".format(pokemon1.name, move1.name))
                                print("\nThe attack missed!")

                    else:
                        print("\n{0} used {1}".format(pokemon1.name, move1.name))
                        print("\n{0} avoided the attack!".format(pokemon2.name))

                    if isinstance(move1,pokemoves.duration_damage_moves):
                        move1.duration -= 1
                        if move1.duration == 0:
                            move1.static_duration = random.randint(2,3)
                            move1.duration = move1.static_duration

                move1.pp -= 1
                
    else:

        if parafreep_check(pokemon2) == False:
            if confusion_check(pokemon2) == False:

                if isinstance(move2,pokemoves.statboost_moves) and move2.target == "self":
                    print("\n{0} used {1}".format(pokemon2.name,move2.name))
                    statboost(pokemon2,move2,pokemon1)
                else:
                    if checkfield(move1):
                        if isinstance(move2,pokemoves.twoturn_damage_moves) and (move2.static_pp%move2.pp)%2 == 0:
                            attack(pokemon2,move2,pokemon1)


                        else:
                                
                            if accuracycheck(move2):
                                if isinstance(move2,pokemoves.damage_moves) or isinstance(move2,pokemoves.duration_damage_moves):
                                    attack(pokemon2,move2,pokemon1)
                                    
                                elif isinstance(move2,pokemoves.statboost_moves):
                                    print("\n{0} used {1}".format(pokemon2.name,move2.name))
                                    statboost(pokemon2,move2,pokemon1)
                                    
                                elif isinstance(move2,pokemoves.damage_statboost_moves):
                                    attack(pokemon2,move2,pokemon1)
                                    statboost(pokemon2,move2,pokemon1)

                                elif isinstance(move2,pokemoves.twoturn_damage_moves):
                                    attack(pokemon2,move2,pokemon1)

                                elif isinstance(move2,pokemoves.status_moves):
                                    print("\n{0} used {1}".format(pokemon2.name,move2.name))
                                    status(move2,pokemon1)

                                elif isinstance(move2,pokemoves.damage_status_moves):
                                    attack(pokemon2,move2,pokemon1)
                                    status(move2,pokemon1)

                                      
                            else:
                                print("\n{0} used {1}".format(pokemon2.name, move2.name))
                                print("\nThe attack missed!")

                    else:
                        print("\n{0} used {1}".format(pokemon2.name, move2.name))
                        print("\n{0} avoided the attack!".format(pokemon1.name))

                    if isinstance(move2,pokemoves.duration_damage_moves):
                        move2.duration -= 1
                        if move2.duration == 0:
                            move2.static_duration = random.randint(2,3)
                            move2.duration = move2.static_duration
                        
                move2.pp -= 1
                            
def printHP(poke):
    if poke.hp > -1:
        print("{0} : [{1}/{2}]   {3}".format(poke.name, poke.hp, poke.static_hp,poke.status1))
    else:
        print("{0} : [0/{1}]    {2}".format(poke.name, poke.static_hp,poke.status1))


def checkgame(pokemon1, pokemon2):
    if pokemon1.hp <= 0:
        print("\n{0} fainted!".format(pokemon1.name))
        return "over"
    if pokemon2.hp <= 0:
        print("\n{0} fainted!".format(pokemon2.name))
        return "over"

def speedcheck():
    global turn
    if pokemon1.speed > pokemon2.speed:
        turn = turns[0]
    elif pokemon1.speed < pokemon2.speed:
        turn = turns[1]
    else:
        turn = random.choice(turns)

print("\nChoose your Pokemon.\n")
while 3 < 4:
    for i in range(1, (len(pokelist) + 1)):
        if i < 10:
            print("{0})   {1}{2}[{3}]".format(i, pokelist[i].name,(15-(len(pokelist[i].name)))*" ",pokelist[i].type.upper()))
        elif i < 100:
            print("{0})  {1}{2}[{3}]".format(i, pokelist[i].name,(15-(len(pokelist[i].name)))*" ",pokelist[i].type.upper()))
        else:
            print("{0}) {1}{2}[{3}]".format(i, pokelist[i].name,(15-(len(pokelist[i].name)))*" ",pokelist[i].type.upper()))
    try:
        pokechoice = int(input("\nPlease enter a number pertaining to the Pokemon of your choice : "))
        pokemon1 = pokelist[pokechoice]()
        break
    except:
        continue
print("\nYou chose {0}.".format(pokemon1.name))

pokechoice = random.randint(1,10)
pokemon2 = pokelist[pokechoice]()
pokemon2.name = "Wild " + pokemon2.name


print("\n{0} appeared.".format(pokemon2.name))
print()

printHP(pokemon1)
printHP(pokemon2)



while pokemon1.hp > 0 and pokemon2.hp > 0:
    speedcheck()
    if turn == turns[0]:
        if isinstance(move1,pokemoves.twoturn_damage_moves) and (move1.static_pp%move1.pp)%2 == 1:
            pass
        elif isinstance(move1,pokemoves.duration_damage_moves) and 0 < move1.duration < move1.static_duration:
            pass
        else:    
            while 1 < 2:
                print("\nChoose a move.\n")
                for i in range(1,5):
                    if isinstance(pokemon1.moves[i],pokemoves.damage_moves) or isinstance(pokemon1.moves[i],pokemoves.twoturn_damage_moves) or isinstance(pokemon1.moves[i],pokemoves.duration_damage_moves):
                        print("\n{0}) {1}{2}| TYPE : {3}".format(i, pokemon1.moves[i].name,(20-(len(pokemon1.moves[i].name)))*" ",pokemon1.moves[i].type.upper()))
                        print("{0}| POWER : {1}, PP : [{2}/{3}]".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].power,pokemon1.moves[i].pp,pokemon1.moves[i].static_pp))
                        print("{0}| ACCURACY : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].accuracy))
                        
                    elif isinstance(pokemon1.moves[i],pokemoves.statboost_moves):
                        print("\n{0}) {1}{2}| STAT : {3},{4}".format(i, pokemon1.moves[i].name,(20-(len(pokemon1.moves[i].name)))*" ",pokemon1.moves[i].stat.upper(),list(filter(lambda u : u!=0,pokemon1.moves[i].boost))))
                        print("{0}| TARGET : {1}, PP : [{2}/{3}]".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].target.upper(),pokemon1.moves[i].pp,pokemon1.moves[i].static_pp))
                        print("{0}| ACCURACY : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].accuracy))

                    elif isinstance(pokemon1.moves[i],pokemoves.damage_statboost_moves):
                        print("\n{0}) {1}{2}| TYPE : {3}".format(i, pokemon1.moves[i].name,(20-(len(pokemon1.moves[i].name)))*" ",pokemon1.moves[i].type.upper()))
                        print("{0}| POWER : {1}, PP : [{2}/{3}]".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].power,pokemon1.moves[i].pp,pokemon1.moves[i].static_pp))
                        print("{0}| ACCURACY : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].accuracy))
                        print("{0}| STAT : {1},{2}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].stat.upper(),list(filter(lambda u : u!=0,pokemon1.moves[i].boost))))
                        print("{0}| TARGET : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].target.upper()))

                    elif isinstance(pokemon1.moves[i],pokemoves.status_moves):
                        print("\n{0}) {1}{2}| TYPE : {3}".format(i, pokemon1.moves[i].name,(20-(len(pokemon1.moves[i].name)))*" ",pokemon1.moves[i].type.upper()))
                        print("{0}| ACCURACY : {1}, PP : [{2}/{3}]".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].accuracy,pokemon1.moves[i].pp,pokemon1.moves[i].static_pp))
                        print("{0}| STATUS : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].effect))

                    elif isinstance(pokemon1.moves[i],pokemoves.damage_status_moves):
                        print("\n{0}) {1}{2}| TYPE : {3}".format(i, pokemon1.moves[i].name,(20-(len(pokemon1.moves[i].name)))*" ",pokemon1.moves[i].type.upper()))
                        print("{0}| POWER : {1}, PP : [{2}/{3}]".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].power,pokemon1.moves[i].pp,pokemon1.moves[i].static_pp))
                        print("{0}| ACCURACY : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].accuracy))
                        print("{0}| STATUS : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].effect))



                movechoice1 = int(input("\nPlease enter a number pertaining to the move of your choice : "))
                try:
                    move1 = pokemon1.moves[movechoice1]
                    if move1.pp == 0:
                        raise IndexError
                    break
                except KeyError:
                    print("\nPlease enter 1,2,3 or 4 depending on the move.")
                    continue
                except IndexError:
                    print("\nThis move has no PP remaining.")
                    continue
        use_move()
        print()
        printHP(pokemon2)
        if isinstance(move1,pokemoves.damage_moves):
            if move1.recoil != 0:
                printHP(pokemon1)
            
        if checkgame(pokemon1, pokemon2) == "over":
            break
        
        turn = turns[1]
        if isinstance(move2,pokemoves.twoturn_damage_moves) and (move2.static_pp%move2.pp)%2 == 1:
            pass
        
        elif isinstance(move2,pokemoves.duration_damage_moves) and move2.duration > 0:
            pass
        
        else:
            movechoice2 = random.randint(1,4)
            move2 = pokemon2.moves[movechoice2]

        use_move()
        print()
        printHP(pokemon1)
        if isinstance(move2,pokemoves.damage_moves):
            if move2.recoil != 0:
                printHP(pokemon2)

        if checkgame(pokemon1, pokemon2) == "over":
            break

        poisonburn_check(pokemon1)
        poisonburn_check(pokemon2)

        if checkgame(pokemon1, pokemon2) == "over":
            break 

        
    else:
        if isinstance(move1,pokemoves.twoturn_damage_moves) and (move1.static_pp%move1.pp)%2 == 1:
            pass

        elif isinstance(move1,pokemoves.duration_damage_moves) and 0 < move2.duration < move2.static_duration:
            pass
        
        else:
            while 1 < 2:
                print("\nChoose a move.\n")
                for i in range(1,5):
                    if isinstance(pokemon1.moves[i],pokemoves.damage_moves) or isinstance(pokemon1.moves[i],pokemoves.twoturn_damage_moves) or isinstance(pokemon1.moves[i],pokemoves.duration_damage_moves):
                        print("\n{0}) {1}{2}| TYPE : {3}".format(i, pokemon1.moves[i].name,(20-(len(pokemon1.moves[i].name)))*" ",pokemon1.moves[i].type.upper()))
                        print("{0}| POWER : {1}, PP : [{2}/{3}]".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].power,pokemon1.moves[i].pp,pokemon1.moves[i].static_pp))
                        print("{0}| ACCURACY : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].accuracy))
                        
                    elif isinstance(pokemon1.moves[i],pokemoves.statboost_moves):
                        print("\n{0}) {1}{2}| STAT : {3},{4}".format(i, pokemon1.moves[i].name,(20-(len(pokemon1.moves[i].name)))*" ",pokemon1.moves[i].stat.upper(),list(filter(lambda u : u!=0,pokemon1.moves[i].boost))))
                        print("{0}| TARGET : {1}, PP : [{2}/{3}]".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].target.upper(),pokemon1.moves[i].pp,pokemon1.moves[i].static_pp))
                        print("{0}| ACCURACY : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].accuracy))

                    elif isinstance(pokemon1.moves[i],pokemoves.damage_statboost_moves):
                        print("\n{0}) {1}{2}| TYPE : {3}".format(i, pokemon1.moves[i].name,(20-(len(pokemon1.moves[i].name)))*" ",pokemon1.moves[i].type.upper()))
                        print("{0}| POWER : {1}, PP : [{2}/{3}]".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].power,pokemon1.moves[i].pp,pokemon1.moves[i].static_pp))
                        print("{0}| ACCURACY : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].accuracy))
                        print("{0}| STAT : {1},{2}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].stat.upper(),list(filter(lambda u : u!=0,pokemon1.moves[i].boost))))
                        print("{0}| TARGET : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].target.upper()))

                    elif isinstance(pokemon1.moves[i],pokemoves.status_moves):
                        print("\n{0}) {1}{2}| TYPE : {3}".format(i, pokemon1.moves[i].name,(20-(len(pokemon1.moves[i].name)))*" ",pokemon1.moves[i].type.upper()))
                        print("{0}| ACCURACY : {1}, PP : [{2}/{3}]".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].accuracy,pokemon1.moves[i].pp,pokemon1.moves[i].static_pp))
                        print("{0}| STATUS : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].effect))

                    elif isinstance(pokemon1.moves[i],pokemoves.damage_status_moves):
                        print("\n{0}) {1}{2}| TYPE : {3}".format(i, pokemon1.moves[i].name,(20-(len(pokemon1.moves[i].name)))*" ",pokemon1.moves[i].type.upper()))
                        print("{0}| POWER : {1}, PP : [{2}/{3}]".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].power,pokemon1.moves[i].pp,pokemon1.moves[i].static_pp))
                        print("{0}| ACCURACY : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].accuracy))
                        print("{0}| STATUS : {1}".format((3+(len(pokemon1.moves[i].name))+(20-(len(pokemon1.moves[i].name))))*" ",pokemon1.moves[i].effect))


                        
                movechoice1 = int(input("\nPlease enter a number pertaining to the move of your choice : "))
                try:
                    move1 = pokemon1.moves[movechoice1]
                    if move1.pp == 0:
                        raise IndexError
                    break
                except(KeyError):
                    print("\nPlease enter 1,2,3 or 4 depending on the move.")
                    continue
                except IndexError:
                    print("\nThis move has no PP remaining.")
                    continue

        if isinstance(move2,pokemoves.twoturn_damage_moves) and (move2.static_pp%move2.pp)%2 == 1:
            pass

        elif isinstance(move2,pokemoves.duration_damage_moves) and move2.duration > 0:
            pass
        
        else:
            movechoice2 = random.randint(1,4)
            move2 = pokemon2.moves[movechoice2]

        use_move()
        print()
        printHP(pokemon1)
        if isinstance(move2,pokemoves.damage_moves):
            if move2.recoil != 0:
                printHP(pokemon2)


        if checkgame(pokemon1, pokemon2) == "over":
            break

        turn = turns[0]

        use_move()
        print()
        printHP(pokemon2)
        if isinstance(move1,pokemoves.damage_moves):
            if move1.recoil != 0:
                printHP(pokemon1)
            


        if checkgame(pokemon1, pokemon2) == "over":
            break 

        poisonburn_check(pokemon2)
        poisonburn_check(pokemon1)

        if checkgame(pokemon1, pokemon2) == "over":
            break 
