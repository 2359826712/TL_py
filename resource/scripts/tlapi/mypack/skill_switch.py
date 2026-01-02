import time
# 自定义技能栏技能    ---  晏成涛
def skill_switch_loop(self):
    # self.set_game_window()
    skill_bar=[
        [429,751],#20  防守坐标  其他按游戏顺序

        [579,714],#0  主动技能开始
        [643,714],#1
        [706,714],#2
        [770,714],#3
        [835,714],#4
        [898,714],#5

        [579,789],#6
        [643,789],#7
        [706,789],#8
        [770,789],#9
        [835,789],#10
        [898,789],#11  主动技能结束

        [1240,714],#12  被动技能开始
        [1306,714],#13
        [1376,714],#14
        [1444,714],#15
        [1240,789],#16
        [1306,789],#17
        [1376,789],#18
        [1444,789],#19  被动技能结束
    ]

    weapons1=[
        [430,352],#20  防守坐标  其他按游戏顺序

        [579,311],#0  主动技能开始
        [643,311],#1
        [706,311],#2
        [770,311],#3
        [835,311],#4
        [898,311],#5

        [579,390],#6
        [643,390],#7
        [706,390],#8
        [770,390],#9
        [835,390],#10
        [898,390],#11  主动技能结束

        [1240,311],#12  被动技能开始
        [1306,311],#13
        [1376,311],#14
        [1444,311],#15
        [1240,390],#16
        [1306,390],#17
        [1376,390],#18  被动技能结束
    ]

    weapons2=[
        [429,533],#20  防守坐标  其他按游戏顺序

        [579,493],#0  主动技能开始
        [643,493],#1
        [706,493],#2
        [770,493],#3
        [835,493],#4
        [898,493],#5

        [579,570],#6
        [643,570],#7
        [706,570],#8
        [770,570],#9
        [835,570],#10
        [898,570],#11  主动技能结束

        [1240,493],#12  被动技能开始
        [1306,493],#13
        [1376,493],#14
        [1444,493],#15
        [1240,570],#16
        [1306,570],#17
        [1376,570],#18  被动技能结束
    ]





    skill_list1 = {}

    skill_list = {
        "Valiant Brawl | Cruel Smite": [weapons1[1][0], weapons1[1][1], skill_bar[5][0], skill_bar[5][1], 0, 4],#450, 615
        "Stunning Blow": [weapons1[3][0], weapons1[3][1], skill_bar[3][0], skill_bar[3][1], 0, 2],
        "Death Blow": [weapons1[4][0], weapons1[4][1], skill_bar[4][0], skill_bar[4][1], 0, 3],
        "Ascending Slash | Charging Slash": [weapons1[10][0], weapons1[10][1], skill_bar[7][0], skill_bar[7][1], 30, 6],
        "Gaia Crash | Frost Cleaving": [weapons1[7][0], weapons1[7][1], skill_bar[8][0], skill_bar[8][1], 15, 7],
        "DaVinci's Courage | DaVinci's Chill": [weapons1[5][0], weapons1[5][1], skill_bar[9][0], skill_bar[9][1], 9, 8],
        "Robust Constitution": [weapons1[13][0], weapons1[13][1], skill_bar[14][0], skill_bar[14][1], 3, 13],
        "Vital Force": [weapons1[14][0], weapons1[14][1], skill_bar[13][0], skill_bar[13][1], 6, 12],
        "Cold Warrior": [weapons1[15][0], weapons1[15][1], skill_bar[15][0], skill_bar[15][1], 12, 14],
        "Victor's Morale": [weapons1[16][0], weapons1[16][1], skill_bar[16][0], skill_bar[16][1], 21, 15],
        "Raging Frenzy": [weapons1[17][0], weapons1[17][1], skill_bar[17][0], skill_bar[17][1], 35, 16],# 装备栏倒二1094, 682
        "Indomitable Armor": [weapons1[19][0], weapons1[19][1], skill_bar[20][0], skill_bar[20][1], 40, 19]
    }
    # if self.af_api.api_GetLocalPlayer().m_level<50:
    # 自定义技能表
    # print(self.profession)
    if self.profession in ("剑弓","弓剑"):
        skill_list1 = {
            "Devastating Smash": [weapons1[11][0], weapons1[11][1], skill_bar[11][0], skill_bar[11][1], 36, 10],
            "Ensnaring Arrow": [weapons2[2][0], weapons2[2][1], skill_bar[6][0], skill_bar[6][1], 0, 5],
            "Zephyr's Nock": [weapons2[1][0], weapons2[1][1], skill_bar[1][0], skill_bar[1][1], 0, 0],#506, 615
            "Strafing": [weapons2[4][0], weapons2[4][1], skill_bar[2][0], skill_bar[2][1], 0, 1],#660, 621
            "Nature's Blessing": [weapons2[5][0], weapons2[5][1], skill_bar[10][0], skill_bar[10][1], 9, 9],
            "Healing Touch": [weapons2[9][0], weapons2[9][1], skill_bar[12][0], skill_bar[12][1], 24, 11],
            "Iron Point Parry": [weapons1[0][0], weapons1[0][1], skill_bar[0][0], skill_bar[0][1], 0, 20],
            "Devoted Shield": [weapons2[19][0], weapons2[19][1], skill_bar[19][0], skill_bar[19][1], 40, 18],# 装备栏第二排第一个983, 682
            "Earth's Blessing": [weapons2[18][0], weapons2[18][1], skill_bar[18][0], skill_bar[18][1], 33, 17],
        }
        if self.af_api.api_GetLocalPlayer().m_level>=50:
            skill_list2 = {"Guillotine Blade": [weapons1[6][0], weapons1[6][1], skill_bar[11][0], skill_bar[11][1], 50, 10]}
            skill_list1.pop("Devastating Smash",None)
            skill_list1.update(skill_list2)
    elif self.profession in ("剑匕","匕剑"):
        skill_list1 = {
            #大剑跳起眩晕
            "Devastating Smash": [weapons1[11][0], weapons1[11][1], skill_bar[11][0], skill_bar[11][1], 36, 10],
            "Inject Venom | Lightning Infusion": [weapons2[3][0], weapons2[3][1], skill_bar[6][0], skill_bar[6][1], 0, 5],
            "Shadow Strike": [weapons2[2][0], weapons2[2][1], skill_bar[1][0], skill_bar[1][1], 0, 0],#506, 615
            "Cleaving Moonlight": [weapons2[1][0], weapons2[1][1], skill_bar[2][0], skill_bar[2][1], 0, 1],#660, 621
            "Brutal Incision | Thunderclouds Bombing": [weapons2[4][0], weapons2[4][1], skill_bar[10][0], skill_bar[10][1], 0, 9],
            "Vampiric Strike": [weapons2[5][0], weapons2[5][1], skill_bar[12][0], skill_bar[12][1], 9, 11],
            "Block Blade": [weapons2[0][0], weapons2[0][1] , skill_bar[0][0], skill_bar[0][1], 0, 20],
            "Shadow Walker": [weapons2[16][0], weapons2[16][1] , skill_bar[19][0], skill_bar[19][1], 35, 18],# 装备栏第二排第一个983, 682
            "Assassin's Step": [weapons2[13][0], weapons2[13][1] , skill_bar[18][0], skill_bar[18][1], 30, 17],
        }
        if self.af_api.api_GetLocalPlayer().m_level>=50:
            skill_list2 = {"Guillotine Blade": [weapons1[6][0], weapons1[6][1], skill_bar[11][0], skill_bar[11][1], 50, 10]}
            skill_list1.pop("Devastating Smash",None)
            skill_list1.update(skill_list2)
    elif self.profession in ("剑盾","盾剑"):
        skill_list1 = {
            #大剑跳起眩晕
            "Devastating Smash": [weapons1[11][0], weapons1[11][1], skill_bar[11][0], skill_bar[11][1], 36, 10],
            "Provoking Roar | Cleaving Roar": [weapons2[5][0], weapons2[5][1], skill_bar[6][0], skill_bar[6][1], 9, 5],
            "Shield Strike | Piercing Strike": [weapons2[1][0], weapons2[1][1], skill_bar[1][0], skill_bar[1][1], 0, 0],#506, 615
            "Counter Barrier | Concentrated Barrier": [weapons2[2][0], weapons2[2][1], skill_bar[2][0], skill_bar[2][1], 0, 1],#660, 621
            "Annihilating Slash": [weapons2[9][0], weapons2[9][1], skill_bar[10][0], skill_bar[10][1], 24, 9],
            "Stalwart Bastion | Great Fury": [weapons2[8][0], weapons2[8][1], skill_bar[12][0], skill_bar[12][1], 18, 11],
            "Shield Survival Technique": [weapons2[0][0], weapons2[0][1] , skill_bar[0][0], skill_bar[0][1], 0, 20],
            "Morale Boost": [weapons2[19][0], weapons2[19][1] , skill_bar[19][0], skill_bar[19][1], 40, 18],# 装备栏第二排第一个983, 682
            "Resilient Mind": [weapons2[14][0], weapons2[14][1], skill_bar[18][0], skill_bar[18][1], 30, 17],
        }
        if self.af_api.api_GetLocalPlayer().m_level>=50:
            skill_list2 = {"Immortal Pride | Blessing of Immortality": [weapons2[6][0], weapons2[6][1] , skill_bar[10][0], skill_bar[10][1], 50, 9],
                           "Guillotine Blade": [weapons1[6][0], weapons1[6][1], skill_bar[11][0], skill_bar[11][1], 50, 10]}
            
            skill_list1.pop("Devastating Smash",None)
            skill_list1.pop("Annihilating Slash",None)
            skill_list1.update(skill_list2)
    elif self.profession in ("剑弩","弩剑"):
        skill_list1 = {
            #大剑跳起眩晕
            "Devastating Smash": [weapons1[11][0], weapons1[11][1], skill_bar[11][0], skill_bar[11][1], 36, 10],

            "Multi-Shot | Rapid Shot | Collision Shot": [weapons2[5][0], weapons2[5][1], skill_bar[6][0], skill_bar[6][1], 9, 5],
            "Quick Fire": [weapons2[1][0], weapons2[1][1], skill_bar[1][0], skill_bar[1][1], 0, 0],#506, 615
            "Mortal Mark | Detonation Mark": [weapons2[3][0], weapons2[3][1], skill_bar[2][0], skill_bar[2][1], 0, 1],#660, 621
            "Selfless Diffusion": [weapons2[7][0], weapons2[7][1], skill_bar[10][0], skill_bar[10][1], 15, 9],
            "Merciless Barrage | Annihilation Barrage Shot | Wild Barrage": [weapons2[11][0], weapons2[11][1], skill_bar[12][0], skill_bar[12][1], 36, 11],
            "Rupturing Parry": [weapons2[0][0], weapons2[0][1] , skill_bar[0][0], skill_bar[0][1], 0, 20],
            "Detection": [weapons2[19][0], weapons2[19][1] , skill_bar[19][0], skill_bar[19][1], 40, 18],# 装备栏第二排第一个983, 682
            "Bloodlust": [weapons2[17][0], weapons2[17][1] , skill_bar[18][0], skill_bar[18][1], 30, 17],
        }
        if self.af_api.api_GetLocalPlayer().m_level>=50:
            skill_list2 = {"Guillotine Blade": [weapons1[6][0], weapons1[6][1], skill_bar[11][0], skill_bar[11][1], 50, 10]}
            skill_list1.pop("Devastating Smash",None)
            skill_list1.update(skill_list2)
    elif self.profession in ("剑法","法剑"):
        skill_list1 = {
            "Devastating Smash": [weapons1[11][0], weapons1[11][1], skill_bar[11][0], skill_bar[11][1], 36, 10],

            "Inner Peace | Thunder Blessing": [weapons2[5][0], weapons2[5][1], skill_bar[6][0], skill_bar[6][1], 9, 5],
            "Serial Fire Bombs | Focused Fire Bombs": [weapons2[1][0], weapons2[1][1], skill_bar[1][0], skill_bar[1][1], 0, 0],#506, 615
            "Chain Lightning": [weapons2[4][0], weapons2[4][1], skill_bar[2][0], skill_bar[2][1], 0, 1],#660, 621
            "Fireball Barrage": [weapons2[7][0], weapons2[7][1], skill_bar[10][0], skill_bar[10][1], 15, 9],
            "Judgment Lightning": [weapons2[11][0], weapons2[11][1], skill_bar[12][0], skill_bar[12][1], 36, 11],
            "Iron Point Parry": [weapons1[0][0], weapons1[0][1], skill_bar[0][0], skill_bar[0][1], 0, 20],
            "Mana Amp": [weapons2[15][0], weapons2[15][1], skill_bar[19][0], skill_bar[19][1], 35, 18],# 装备栏第二排第一个983, 682
            "Asceticism": [weapons2[14][0], weapons2[14][1], skill_bar[18][0], skill_bar[18][1], 30, 17],

        }
        if self.af_api.api_GetLocalPlayer().m_level>=50:
            skill_list2 = {"Guillotine Blade": [weapons1[6][0], weapons1[6][1], skill_bar[11][0], skill_bar[11][1], 50, 10]}
            skill_list1.pop("Devastating Smash",None)
            skill_list1.update(skill_list2)
    elif self.profession in ("剑奶","奶剑"):
        skill_list1 = {
            "Devastating Smash": [weapons1[11][0], weapons1[11][1], skill_bar[11][0], skill_bar[11][1], 36, 10],

            "Clay's Salvation | Janice's Rage": [weapons2[7][0], weapons2[7][1], skill_bar[6][0], skill_bar[6][1], 15, 5],
            "Touch of Despair": [weapons2[1][0], weapons2[1][1], skill_bar[1][0], skill_bar[1][1], 0, 0],#506, 615
            "Swift Healing": [weapons2[3][0], weapons2[3][1], skill_bar[2][0], skill_bar[2][1], 0, 1],#660, 621
            "Blessed Barrier | Fighting Spirit Barrier": [weapons2[10][0], weapons2[10][1], skill_bar[10][0], skill_bar[10][1], 30, 9],
            "Invincible Wall": [weapons2[11][0], weapons2[11][1], skill_bar[12][0], skill_bar[12][1], 36, 11],
            "Iron Point Parry": [weapons1[0][0], weapons1[0][1], skill_bar[0][0], skill_bar[0][1], 0, 20],
            "Devotion and Emptiness": [weapons2[14][0], weapons2[14][1], skill_bar[18][0], skill_bar[18][1], 30, 17],
            "Vampiric Contract": [weapons2[16][0], weapons2[16][1], skill_bar[19][0], skill_bar[19][1], 35, 18],# 装备栏第二排第一个983, 682
            
        }
        if self.af_api.api_GetLocalPlayer().m_level>=50:
            skill_list2 = {"Guillotine Blade": [weapons1[6][0], weapons1[6][1], skill_bar[11][0], skill_bar[11][1], 50, 10],
                           "Ray of Disaster": [weapons2[12][0], weapons2[12][1], skill_bar[1][0], skill_bar[1][1], 50, 0]
                           }
            skill_list1.pop("Devastating Smash",None)
            skill_list1.pop("Touch of Despair",None)
            skill_list1.update(skill_list2)
    elif self.profession in ("剑枪","枪剑"):
        skill_list1 = {
            "Devastating Smash": [weapons1[11][0], weapons1[11][1], skill_bar[11][0], skill_bar[11][1], 36, 10],

            "Vicious Fury | Brutal Fury | Explosive Fury": [weapons2[5][0], weapons2[5][1], skill_bar[6][0], skill_bar[6][1], 9, 5],
            "Culling Arc | Flaming Arc": [weapons2[1][0], weapons2[1][1], skill_bar[1][0], skill_bar[1][1], 0, 0],#506, 615
            "Unyielding Sentinel | Sentinel's Bastion": [weapons2[8][0], weapons2[8][1], skill_bar[2][0], skill_bar[2][1], 18, 1],#660, 621
            "Rising Slash | Slaughtering Slash": [weapons2[9][0], weapons2[9][1], skill_bar[10][0], skill_bar[10][1], 24, 9],
            "Cyclonic Fury | Phoenix Barrage": [weapons2[11][0], weapons2[11][1], skill_bar[12][0], skill_bar[12][1], 36, 11],
            "Iron Point Parry": [weapons1[0][0], weapons1[0][1], skill_bar[0][0], skill_bar[0][1], 0, 20],
            "Retaliatory Strike": [weapons2[17][0], weapons2[17][1], skill_bar[18][0], skill_bar[18][1], 30, 17],
            "Malice Surge": [weapons2[19][0], weapons2[19][1], skill_bar[19][0], skill_bar[19][1], 39, 18],# 装备栏第二排第一个983, 682
        }
        skill_list3={"Bloodleech Aura": [weapons2[7][0], weapons2[7][1], skill_bar[8][0], skill_bar[8][1], 15, 7]}
        skill_list.pop("Gaia Crash | Frost Cleaving", None)
        skill_list1.update(skill_list3)
        if self.af_api.api_GetLocalPlayer().m_level>=50:
            skill_list2 = {"Guillotine Blade": [weapons1[6][0], weapons1[6][1], skill_bar[11][0], skill_bar[11][1], 50, 10]}
            skill_list1.pop("Devastating Smash",None)
            skill_list1.update(skill_list2)
    else:
        print("职业输入错误,请重新输入 (剑弓/剑匕/剑盾/剑弩/剑法/剑奶/剑枪)")
        return False
    
    skill_list.update(skill_list1)
    # 未装备的技能表的坐标
    not_skill_xy = []

    # 未装备的技能表的名字
    not_skill_name = []

    # 打开技能界面
    def open_or_close_skill():
        if self.find_png("other\\skill_page.bmp"):
            self.mouse_sim_click(200,140,click_n=2)

            return True
        self.click_keyboard("k")
        time.sleep(1)
        return False
    
    # 关闭技能界面
    def shut_or_close_skill():
        if self.find_png("other\\skill_page.bmp"):
            self.click_keyboard("k")
            time.sleep(1)
            return False
        return True

    # 判断技能是否穿戴
    def is_skill_wear(skill_name):
        for skill in self.af_api.api_GetQuickSlots():
            if skill.m_Name !="" and skill.m_Name in skill_name:
                return True
        return False
    # 判断技能位置是否正确
    def is_skill_position(skill_name, index):
        for i, skill in enumerate(self.af_api.api_GetQuickSlots()):
            if skill.m_Name !="" and skill.m_Name in skill_name:
                # if skill.m_Name =="DaVinci's Courage":
                #     print(i)
                if index == i:
                    # print(skill.m_Name)
                    return True
        return False
    
    # 取消技能
    def cancel_skill():
        # 判断技能是否穿戴
        def is_skill_wear1(skill_list):
            for skill in self.af_api.api_GetQuickSlots():
                if skill.m_Name in skill_list:
                    return True
            return False
        
        skill=["Zephyr's Nock",
               "Ensnaring Arrow",
               "Decisive Sniping",
               "Strafing"]
        point_list=[
            [835,714],#4
            [898,714],#5
            [579,789],#6
            [643,789],#7
        ]
        if self.profession not in ("剑弓","弓剑") and self.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Fortress Aron":
            if is_skill_wear1(skill):
                for point in point_list:
                    self.mouse_sim_click(point[0], point[1], click_sleep=0.2)
                    time.sleep(0.5)
                    self.mouse_sim_click(point[0], point[1], click_sleep=0.2)
                return False
            return True
        return True


    # 获取未装备的技能
    def obtain_skills():
        level = self.af_api.api_GetLocalPlayer().m_level
        for k, v in skill_list.items():
            if not is_skill_wear(k):
                if level >= v[4]:
                    not_skill_name.append(k)
                    not_skill_xy.append(v)
            else:
                # print(k)
                if not is_skill_position(k, v[5]) and level >= v[4]:
                    # print(k)
                    not_skill_name.append(k)
                    not_skill_xy.append(v)
        if len(not_skill_xy) == len(not_skill_name) and not_skill_name:
            print("有技能可替换")
            return True
        return False

    # 点击
    def click_skill(k):
        self.mouse_sim_click(k[0], k[1], click_sleep=0.2)
        time.sleep(0.5)
        self.mouse_sim_click(k[2], k[3], click_sleep=0.2)
        time.sleep(0.1)  

    # 装备/替换技能
    def update_skill():
        if obtain_skills():
            for skill in not_skill_xy:
                click_skill(skill)
            return False
        return True

    if not obtain_skills():
        # print("无技能可替换")
        return

    # 判断副武器
    if not self.check_secont_weapon_equipment():
        return
    
    
    # 切换武器
    self.change_weaponindex(0)


    current_time = time.time()
    a = 0
    while True:
        not_skill_xy = []
        not_skill_name = []
        
        if a >= 10:
            print("技能页面无法打开")
            return False
        # bool1 = False
        a += 1
        if self.find_png("item\\tip_next_item.bmp"):
            self.click_keyboard("esc")
            time.sleep(0.5)
            continue
        my_time = time.time()
        if my_time - current_time >= 120:
            if self.find_png("other\\skill_page.bmp"):
                self.click_keyboard("k")
                time.sleep(1)
                print("技能替换有异常")
                return False
        if self.find_png("other\\don_show_Skill.bmp",1):
            self.click_keyboard("esc")
            continue
        if not open_or_close_skill():
            continue
        if not cancel_skill():
            continue
        if not update_skill():
            continue
            
        print("无技能可替换")
        if not shut_or_close_skill():
            return True