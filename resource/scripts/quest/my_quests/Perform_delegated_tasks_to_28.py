import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def contract_quest(tl_api: TLApi):
    def move(x, y, z):
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, x, y, z) > 200:
            if not tl_api.path_move_position(x, y, z): return
            time.sleep(0.1)
        return True

    def to_position():
        print(1)
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Monolith Wastelands":
            print(11)
            tl_api.teleport("Monolith Wastelands")
            time.sleep(5)
            if not tl_api.path_move_position(-249166.0625, 661937.375, -38806.65625): return
            f_list = [
                [-248309.515625, 661030.5625, -41252.56640625]
            ]
            tl_api.fly_moving(f_list)
            return
        wp = tl_api.get_sorted_list("Waypoint")
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Monolith Wastelands" and wp and tl_api.target_distance(wp[0]) < 10:
            print(22)
            if not tl_api.move_position(-249166.0625, 661937.375, -38806.65625): return
            f_list = [
                [-248309.515625, 661030.5625, -41252.56640625]
            ]
            tl_api.fly_moving(f_list)

    def gather(point, name):
        def end_move():
            mos = tl_api.get_sorted_list(name)
            if mos and tl_api.target_distance(mos[0]) < 2:
                return True
            return False

        def end_move1():
            mos = tl_api.get_sorted_list(name)
            if mos:
                return True
            return False

        tl_api.path_move_position(point[0], point[1], point[2], end_move1)
        get_list = tl_api.get_sorted_list(name)
        if get_list:
            tl_api.path_move_position(get_list[0].m_x, get_list[0].m_y, get_list[0].m_z, end_move)
            tl_api.active_npc(name, 250)
        else:
            tl_api.path_move_position(point[0], point[1], point[2], end_move)

    def attack(point, name):
        def end_move():
            mos = tl_api.get_sorted_list([name])
            if mos and tl_api.target_distance(mos[0]) < 20:
                return True
            return False

        if tl_api.point_distance(point[0], point[1], point[2]) > 9000:
            tl_api.path_move_position(point[0], point[1], point[2], end_move)
        mos_list = tl_api.get_sorted_list([name])
        if mos_list:
            tl_api.attack_target(mos_list[0])
            time.sleep(0.1)
        else:
            tl_api.path_move_position(point[0], point[1], point[2], end_move)

    def task_index(contract):
        for task in tl_api.af_api.api_GetTasks(1):
            if task.m_Name == contract:
                if len(task.m_ExecutionList) > 1:
                    return len(task.m_ExecutionList) - 1
        return False

    def first_step(contract, index):
        for task in tl_api.af_api.api_GetTasks(1):
            if task.m_Name == contract:
                if task.m_ExecutionList[index - 1][0] == task.m_ExecutionList[index - 1][1]:
                    return True
                return False

    def The_Burning_Sands():
        contract = "The Burning Sands"
        index = task_index(contract)
        if index:
            if not first_step(contract, index):
                print(f"{contract}第一步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Flame Fighter")
                tl_api.hit_hatred_monster()

            if first_step(contract, index):
                print(f"{contract}第二步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Flame Sentry")
                tl_api.hit_hatred_monster()

    def The_Vienta_Boys_Trinket():
        contract = "The Vienta Boy's Trinket"
        index = task_index(contract)
        if index:
            if not first_step(contract, index):
                print(f"{contract}第一步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Flame Fighter")
                tl_api.hit_hatred_monster()

            if first_step(contract, index):
                print(f"{contract}第二步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                gather(point, "Adventurer's Bag")
                tl_api.hit_hatred_monster()

    def Ready_Set__Run_():
        contract = "Ready, Set... Run!"
        index = task_index(contract)
        if index:
            if not first_step(contract, index):
                print(f"{contract}第一步.......")
                point = [-253360.734375, 657750.625, -41130.59765625]
                attack(point, "Desert Cobra")
                tl_api.hit_hatred_monster()

            if first_step(contract, index):
                print(f"{contract}第二步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                gather(point, "Adventurer's Bag")
                tl_api.hit_hatred_monster()

    def Healthy_Ingredients():
        point = [-253360.734375, 657750.625, -41130.59765625]
        attack(point, "Desert Cobra")
        tl_api.hit_hatred_monster()

    def Wiggling_Underfoot():
        point = [-253360.734375, 657750.625, -41130.59765625]
        attack(point, "Desert Cobra")
        tl_api.hit_hatred_monster()

    def Lost_Bags():
        contract = "Lost Bags"
        index = task_index(contract)
        if index:
            if not first_step(contract, index):
                print(f"{contract}第一步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Fanged Desert Flower")
                tl_api.hit_hatred_monster()

            if first_step(contract, index):
                print(f"{contract}第二步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                gather(point, "Adventurer's Bag")
                tl_api.hit_hatred_monster()

        pass

    def First_Degree_Burn_Warning():
        contract = "First Degree Burn Warning"
        index = task_index(contract)
        if index:
            if not first_step(contract, index):
                print(f"{contract}第一步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Flame Fighter")
                tl_api.hit_hatred_monster()

            if first_step(contract, index):
                print(f"{contract}第二步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Flame Swashbuckler")
                tl_api.hit_hatred_monster()

        pass

    def Contaminated_Desert_Monsters():
        contract = "Contaminated Desert Monsters"
        index = task_index(contract)
        if index:
            if not first_step(contract, index):
                print(f"{contract}第一步.......")
                point = [-253360.734375, 657750.625, -41130.59765625]
                attack(point, "Desert Cobra")
                tl_api.hit_hatred_monster()

            if first_step(contract, index):
                print(f"{contract}第二步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Fanged Desert Flower")
                tl_api.hit_hatred_monster()

        pass

    def Turning_Tail():
        contract = "Turning Tail"
        index = task_index(contract)
        if index:
            if not first_step(contract, index):
                print(f"{contract}第一步.......")
                point = [-253360.734375, 657750.625, -41130.59765625]
                attack(point, "Desert Cobra")
                tl_api.hit_hatred_monster()

            if first_step(contract, index):
                print(f"{contract}第二步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                gather(point, "Adventurer's Bag")
                tl_api.hit_hatred_monster()

        pass

    def A_Merchants_Lament():
        contract = "A Merchant's Lament"
        index = task_index(contract)
        if index:
            if not first_step(contract, index):
                print(f"{contract}第一步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Flame Sentry")
                tl_api.hit_hatred_monster()

            if first_step(contract, index):
                print(f"{contract}第二步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Flame Swashbuckler")
                tl_api.hit_hatred_monster()

        pass

    def Raucous_Rabble():
        contract = "Raucous Rabble"
        index = task_index(contract)
        if index:
            if not first_step(contract, index):
                print(f"{contract}第一步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Flame Sentry")
                attack(point, "Flame Swashbuckle")
                tl_api.hit_hatred_monster()

            if first_step(contract, index):
                print(f"{contract}第二步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                gather(point, "Adventurer's Bag")
                tl_api.hit_hatred_monster()

    def Thorny_Flowers():
        point = [-248309.515625, 661030.5625, -41252.56640625]
        attack(point, "Fanged Desert Flower")
        tl_api.hit_hatred_monster()

    def Petals_of_Pink():
        point = [-248309.515625, 661030.5625, -41252.56640625]
        attack(point, "Fanged Desert Flower")
        tl_api.hit_hatred_monster()

    def Lost_Keepsake():
        contract = "Lost Keepsake"
        index = task_index(contract)
        if index:
            if not first_step(contract, index):
                print(f"{contract}第一步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                attack(point, "Fanged Desert Flower")
                tl_api.hit_hatred_monster()

            if first_step(contract, index):
                print(f"{contract}第二步.......")
                point = [-248309.515625, 661030.5625, -41252.56640625]
                gather(point, "Adventurer's Bag")
                tl_api.hit_hatred_monster()

        pass

    def check_contract(task_table):
        for task in tl_api.af_api.api_GetTasks(1):
            for i in task_table:
                if task.m_Name == i:
                    return task.m_Name
        return False

    quest_table = [
        "Healthy Ingredients",  # Desert Cobra * 12,,,
        "Wiggling Underfoot",  # Desert Cobra * 14,,,
        "Lost Bags",  # step*2 Adventurer's Bag*1  Fanged Desert Flower*4,,,
        "First Degree Burn Warning",  # Flame Fighter*4 Flame Swashbuckler*4,,,
        "Contaminated Desert Monsters",  # Desert Cobra * 9 Fanged Desert Flower*2,,,
        "Turning Tail",  # step*2 Adventurer's Bag*1  Desert Cobra * 12,,,
        "A Merchant's Lament",  # Flame Sentry*2 Flame Swashbuckler*4,,,
        "Raucous Rabble",  # Flame Sentry*2 Flame Swashbuckler*4  Adventurer's Bag*1,,,
        "Thorny Flowers",  # Fanged Desert Flower*8,,,
        "Petals of Pink",  # Fanged Desert Flower,,,
        "Lost Keepsake",  # step*2 Adventurer's Bag*1  Fanged Desert Flower*4,,,
        "Ready, Set... Run!",  # step*2 Adventurer's Bag*1  Desert Cobra ,,,
        "The Vienta Boy's Trinket",  # Flame Fighter  Adventurer's Bag*1 ...
        "The Burning Sands",  # Flame Fighter*4 Flame Sentry*4 ,,,
    ]
    to_position()
    contract_name = check_contract(quest_table)
    if not contract_name:
        return
    print(f"执行{contract_name} ")
    func_name = tl_api.clear_text(contract_name)
    func = eval(func_name)
    func()
    time.sleep(0.5)
