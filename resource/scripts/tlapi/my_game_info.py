# 各类定义表
# = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
# 主副手武器
one_weapon = [
    "Broadsword of the Resistance", 
    "Guardian Warblade"
    ]
second_weapon = [
    "Forgotten Longbow",
    "Forgotten Staff",
    "Forgotten Sword",
    "Forgotten Crossbows",
    "Forgotten Daggers",
    "Forgotten Wand",
    "Sparring Longspear"
    "Sniper Longbow",
    "Arcane Staff",
    "Manasteel Sword",
    "Watchkeeper Blade",
    "Utility Daggers",
    "Inquisition Rod",
    "Combat Halberd",
    ]

# 副武器职业匹配表
weapon_select = {
    "white" : {
        "剑弓" : "Forgotten Longbow",
        "剑法" : "Forgotten Staff",
        "剑盾" : "Forgotten Sword",
        "剑弩" : "Forgotten Crossbows",
        "剑匕" : "Forgotten Daggers",
        "剑奶" : "Forgotten Wand",
        "剑枪" : "Sparring Longspear",
        },
    "green" : {
        "剑弓" : "Sniper Longbow",
        "剑法" : "Arcane Staff",
        "剑盾" : "Manasteel Sword",
        "剑弩" : "Watchkeeper Blade",
        "剑匕" : "Utility Daggers",
        "剑奶" : "Inquisition Rod",
        "剑枪" : "Combat Halberd",
        }
    }

# 传送点区域表
area_list = {
    "Kastleton": [0x15523809245ECAF8, 911, 498],  # 凯斯勒村庄
    "Golden Rye Pastures": [0x15523807245EC9C2, 576, 386],  # 金光黑麦农场
    "Windhill Shores": [0x1552380B245EC9C3, 745, 397],  # 风丘海岸
    "Blackhowl Plains": [0x15523801245EC9C1, 644, 666], # 暗嚎平原
    "Urstella Fields": [0x15523804245EC9C2, 626, 493], # 白熊原
    "Starlight Observatory Ruins": [0x1552380F245ECAF9, 819, 349], # 天文台
    "Carmine Forest": [0x15523800245EC9C1, 846, 442], #殷红林
    "Nesting Grounds": [0x15A33813257F1EFC, 919, 763], #骇鸟平原
    "Vienta Village": [0x15523830245EC6EB, 928, 387], # 维亚塔村庄
    "Monolith Wastelands": [0x1552381A245EBCE2, 868, 520], # 契石沙漠
    "Titanreach Ruins": [0x15533913270BE61D, 760, 429],  # 泰坦里奇废墟
    "Stonegard Castle": [0x15523837245EC6ED, 797, 331],  # 岩石城堡
    "Abandoned Stonemason Town": [0x1552380E245EC5A3, 692, 582],  # 废弃的石匠村
    "Sandworm Lair": [0X1552380C245EC5A5, 905, 728], #沙虫巢穴
    "Moonlight Desert": [0x1552381B245EBCE2, 965, 711],  # 月光沙漠
    "Sanctuary Oasis": [0x15523831245EC6ED, 850, 499],  # 圣所绿洲
    "Daybreak Shore": [0x15523815245EBCE1, 1061, 345],  # 黎明海岸
    "The Raging Wilds": [0x15523832245EC5A5, 851, 468],  # 怒木荒野
    "Ant Nest": [0x1552380D245EC5A5, 838, 538],  # 蚁穴
    "Manawastes": [0x15523817245EBCE1, 916, 452], #魔力荒原
    "Sanctum of Desire": [0x15538814245EBCE1, 849, 495], #欲望圣所
    "Temple of Sylaveth": [0x1552380F245EC5A4, 784, 659], # 希拉贝斯
    "Syleus's Abyss": [0x15523808245EC9C4, 710, 490], # 希雷乌斯
    "Canina Village": [0x15523836245EC6ED, 809, 426], # 利齿村
    "Grayclaw Forest": [0x15523813245EBC4D, 574, 522], # 灰爪森林
    "Akidu Valley": [0x15523816245EBCE1, 584, 441], #亚齐图峡谷
    "Watcher's Post": [0x1552380C245ECAF9, 871, 515], #监视队驻地
    "Purelight Tower": [0x1552380E245ECAF9, 857, 437], # 净化之塔
    "Purelight Hill": [0x15523805245EC9C3, 1051, 647],  # 净化山丘
    "Ruins of Turayne": [0x15523813245EC878, 784, 629], # 图拉内废墟
    "Shadowed Crypt": [0x1552380A245EC9C3, 728, 567], #暗黑灵骨堂
    "Fonos Basin": [0x15523806245EC9C2, 890, 515], #兽人营地
    "Shattered Temple": [0x15523803245EC9C0, 1070, 412], #残破神殿
    "Saurodoma Island": [0x153938132BC3720B, 724, 397], #里札特岛
    
    "Bercant Manor" : [0x15A3380327C8657D], # 贝尔坎特庄园
    "Crimson Manor" : [0x15A3380027C86598], # 克林森庄园
    "Herba Village" : [0x15A3380127C865DD], # 赫乐巴村庄
    "Forest of the Great Tree" : [0x15A3381C27C86547], # 巨木森
    "Swamp of Silence" : [0x15A3381D27C8655A], # 沉默湿地
    "Black Anvil Forge" : [0x15A3380227C8656B], # 黑铁钻驻地
    "Quietis's Demesne" : [0X15A3381327C864F4], #奎提斯统治区    
}

# 防守反击表
defeat_skill = [
    # --暗嚎平原
    "Skill_WolfLongcoat_ThreateningClaw", # Blackhowl Wolf, Shrewd Wolf
    "Skill_WolfFemale_CriticalBite", # Fierce Wolf
    "Skill_WolfLeader_CombatStart", # Brutal Wolf

    # --白熊原
    "Skill_L1MidgetFootman_JumpingCutDown", # Goblin Agitator, Goblin Fighter
    "Skill_L1MidgetLeader_SpinCutDown", # Goblin Butcher
    "Skill_L1MidgetWarrior_SmashingHead", # Goblin Strongarm
    "Skill_L1MidgetShaman_StoneSpore", # Goblin Shaman
    "Skill_L1MidgetBerserker_PowerSlashDown", # Giant Goblin Butcher

    # 殷红林
    "Skill_MazeForestSpiderQueen_DashAttack", # 蜘蛛女王

    # --希拉贝斯教堂
    "Skill_GrankainPriestReaperS100A_UpperSlash", # 希拉贝斯
    "Skill_GrankainPriestAssassinS100A_ChargeSlash", # 希拉贝斯

    # 爬塔
    "Skill_MazeOrcLowWarlord_TripleSwing3", # 第一层

    # 契石沙漠
    "Skill_DesertThiefAssassin_CriticalSwing", # Flame Swashbuckler ; Scarf-Wrapped Flame Swashbuckler
    "Skill_DesertThiefTorchBlunt_ChargeSwing", # Flame Fighter

    # 石匠村
    "Skill_ScorpionNormal_TailAttack", # Sand Scorpion
    "Skill_MandragoraPoison_SpitPoison_ST", # Deadly Mandrake
    "Skill_MandragoraNormal_Shout", # Mandrake
    # "Skill_ScorpionCrescent_SandStorm", # Giant Crystal Scorpion
    "Skill_ScorpionCrescent_TailWhip", # Giant Crystal Scorpion

    # 心脏副本
    "Skill_AntiKingArmyLowCommander_PowerSlashA_INS", #战士
    "Skill_AntiKingArmyLowArcherS100B_PowerArchery_INS", #弓箭手
    
    # 鸟巢
    "Skill_TerrorBirdLeader_Dash", #boss反击
    "Skill_TerrorBirdLeader_ContinuousAttack", #boss反击

    # 沙虫巢穴
    "Skill_CentipedeCorruption_BodySwing", # 沙虫首领
    
    "Skill_AntiKingArmyDarkKnightS100A_SmashAttack", #净化之塔副本boss

    "Skill_DesertThiefBlunt_ChargeSwing_DA", # Flame Fighter
    "Skill_DesertThiefBlunt_ChargeSwing",  # Flame Fighter
    
    #怒木荒野
    "Skill_GolemStoneCore_Stamp", #高伦boss

    # Archwizard Royal Guard
    # "Skill_MazeImmortalGuardianBerserker_TimingDefenceA",
    # "Skill_MazeImmortalGuardianBerserker_TimingDefenceB",
    # "Skill_MazeImmortalGuardianBerserker_TimingDefenceC",
    
    # Water Golem
    "Skill_FrozenGolemRageFootman_FrostBash",
    # Armadillo
    "Skill_ArmadilloNormal_TailSwing",

    # Lethal Venom Cobra
    "Skill_CobraPoisonTeeth_PoisonBite"
    ]

lost = ["", "Precision Dash", "Decisive Sniping"]

recover = ["Nature's Blessing", "DaVinci's Courage", "DaVinci's Chill", "Healing Touch", "Immortal Pride", "Swift Healing", "Clay's Salvation"]

mana = ["Inner Peace"]

# 键盘按键表
ascii_dict = {
        "0": 48,
        "1": 49,
        "2": 50,
        "3": 51,
        "4": 52,
        "5": 53,
        "6": 54,
        "7": 55,
        "8": 56,
        "9": 57,
        "a": 65,
        "b": 66,
        "c": 67,
        "d": 68,
        "e": 69,
        "f": 70,
        "g": 71,
        "h": 72,
        "i": 73,
        "j": 74,
        "k": 75,
        "l": 76,
        "m": 77,
        "n": 78,
        "o": 79,
        "p": 80,
        "q": 81,
        "r": 82,
        "s": 83,
        "t": 84,
        "u": 85,
        "v": 86,
        "w": 87,
        "x": 88,
        "y": 89,
        "z": 90,
        "f10": 121,
        "esc": 27,
        "enter": 13,
        "space": 32,
        "backspace": 8,
        "shift": 160,
        'ctrl': 17,
        "left": 37,
        "up": 38,
        "right": 39,
        "down": 40,
        ".": 190,
        "`": 192,
        "]": 221,
        "-": 189,
        "=": 187,
        "/": 191,
        "pageup": 33,
        "f8": 119,
    }

# 技能按键偏移表
skill_dict = {
        "0": '1',
        '1': '2',
        '2': '3',
        '3': '4',
        '4': '5',
        '5': '6',
        '6': '7',
        '7': '8',
        '8': '9',
        '9': '0',
        '10': '-',
        '11': "="
    }
