import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def contract_quest(tl_api: TLApi):
    # 初始任务信息表
    task_info = {
        "Urstella Fields" : {"attack_List" :[], "gather_List":[]},
        "Carmine Forest" : {"attack_List" :[], "gather_List":[]},
        "Nesting Grounds" : {"attack_List" :[], "gather_List":[]},
    }
    # 清理 信息表 task_info
    def clear_task_info():
        for map, info in task_info.items():
            for key, target in info.items():
                target.clear()
    
    # 通用攻击
    def attack_target(point, name):
        def callable():
            mos = tl_api.get_sorted_list(name)
            if mos:
                return True
            return False
        mos = tl_api.get_sorted_list(name)
        if mos:
            tl_api.attack_target(mos[0])
            tl_api.hit_hatred_monster()
        else:
            for k,v in enumerate(point):
                tl_api.path_move_position(*v,callable) 

    # 通用采集物品
    def gather_item(map_name, item_name, sleep, position):
        lost_z = 600
        # 采集目标寻路停止
        def end_to_move():
            list = tl_api.get_sorted_list(item_name)
            if list and tl_api.target_distance(list[0]) < 2:
                return True
            return False
        
        # 查找目标寻路停止
        def end_to_gather():
            list = tl_api.get_sorted_list(item_name)
            npc = tl_api.get_sorted_list(10)
            if npc:
                for k in npc:
                    if k.m_utf8name in task_info[map_name]["attack_List"]:
                        tl_api.attack_target(k)
                        return True
            if list and abs(tl_api.af_api.api_GetLocalPlayer().m_z - list[0].m_z) < lost_z:
                return True
            return False

        # 整理获取到的采集物数据
        def clear_gather_info(list):
            if not list:
                return False
            for k in list:
                if abs(tl_api.af_api.api_GetLocalPlayer().m_z - k.m_z) < lost_z:
                    return True
            return False

        gather_list = tl_api.get_sorted_list(item_name)
        # if not gather_list and position:
        if not clear_gather_info(gather_list):
            for k, v in enumerate(position):
                if not tl_api.path_move_position(*v, end_to_gather):
                    break
            return
        
        # 切换为经典模式
        tl_api.change_game_mode("Classic Mode enabled.")

        for gather in gather_list:
            if abs(tl_api.af_api.api_GetLocalPlayer().m_z - gather.m_z) < lost_z:
                tl_api.path_move_position(gather.m_x, gather.m_y, gather.m_z, end_to_move)
                tl_api.af_api.api_FacingCoordinates(gather.m_x, gather.m_y, gather.m_z)
                time.sleep(0.5)
                tl_api.af_api.api_SelectObject(gather.m_id)
                time.sleep(0.1)
                tl_api.click_keyboard("f")
                time.sleep(1)
                tl_api.wait_for_active()
                break

    # 区分委托任务中的打怪和采集
    def check_text_attack(name, value):
        region = quest_table[name]["region"]
        if "Defeat" in value or "Collect 's" in value:
            for i in quest_table[name]["attack"]:
                # attack_List.append(i)
                task_info[region]["attack_List"].append(i)

        elif "Collect" in value or "Investigate" in value or value == "":
            for i in quest_table[name]["gather"]:
                # gather_List.append(i)
                task_info[region]["gather_List"].append(i)

    
    # 判断 委托子任务是否完成
    def get_task_info():
        for task in tl_api.af_api.api_GetTasks(1):
            for id, value in enumerate(task.m_ExecutionList):
                # print(value)
                if value[0] != value[1]:
                    check_text_attack(task.m_Name,value[4])

    # 元素包含匹配
    def element_included(list1, list2):
        return any(elem in list2 for elem in list1)
    
    # 子集匹配
    def is_subset(subset, superset):
        return set(subset).issubset(set(superset))

    # 获取打怪路径 / 采集路径
    def quest_line_list(name):
        for k,v in line_list.items():
            if element_included(name,k):
                return k, v
        return False
        
    # 打怪路径 / 采集路径 表
    line_list = {
        # 白熊原
        ("Goblin Stone Thrower", "Goblin Shaman", "Goblin Fighter", "Goblin Strongarm", "Goblin Butcher") : [
            [-387830.0625, 552604.625, -45951.3046875],
            [-375474.84375, 555536.6875, -45944.73046875],
            [-363162.40625, 553833.625, -45866.6015625],
            [-357052.78125, 555222.9375, -45585.10546875],
            [-378792.625, 569466.8125, -47002.53125]
            ],
        ("Sack of Plundered Food", "Goblin Ritual Tool") :[
            [-387830.0625, 552604.625, -45951.3046875],
            [-375474.84375, 555536.6875, -45944.73046875],
            [-363162.40625, 553833.625, -45866.6015625],
            [-357052.78125, 555222.9375, -45585.10546875],
            [-378792.625, 569466.8125, -47002.53125]
            ],
        ("Mana Recording Device") : [
            [-364921.9375, 546385.0, -44776.96484375]
            ],

        # 骇鸟平原
        ("Thick-Billed Terror Bird", "Quillix", "Feathered Terror Bird", "Headcrusher Terror Bird") : [
            [-317895.5625, 599038.375, -45456.44921875],
            [-311309.59375, 588262.75, -44521.125],
            [-317791.03125, 577705.875, -45704.10546875],
            [-327994.90625, 564504.625, -45634.953125]
            ],
        ("Clear Water") : [
            [-301167.75, 562569.1875, -45850.87890625]
            ],
        ("Moon Lantern Flower") : [
            [-318743.625, 597778.375, -45677.9375]
            ],

        # 殷红林
        ("Blood Spider", "Spider Cocoon", "Lantern Spider", "Toximaw Spider", "Fanged Boar", "Weald Spider") : [
            [-312392.59375, 522701.96875, -48269.7265625],
            [-307794.1875, 528687.4375, -47569.6640625],
            [-314500.0, 529945.125, -47886.48828125],
            [-323868.1875, 527388.4375, -48325.98046875]
            ],
        ("Old Treasure Chest") : [
            [-312392.59375, 522701.96875, -48269.7265625],
            [-307794.1875, 528687.4375, -47569.6640625],
            [-314500.0, 529945.125, -47886.48828125],
            [-323868.1875, 527388.4375, -48325.98046875]
            ],

    }

    # 天文台地区 委托表 {任务名 : 任务地区任务攻击目标，任务采集目标}
    quest_table = {
        # 白熊原
        "Unsettling Weather" : {
            "region" : "Urstella Fields",
            "attack" : [],
            "gather" : ["Mana Recording Device"]
            },
        "Wendy's Request" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Stone Thrower"],
            "gather" : []
            },
        "Shamans' Plot" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Shaman", "Goblin Fighter"],
            "gather" : []
            },
        "Looted Food" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Strongarm", "Goblin Fighter"],
            "gather" : ["Sack of Plundered Food"]
            },
        "Destroy the Ritual Tools" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Strongarm", "Goblin Fighter"],
            "gather" : ["Goblin Ritual Tool"]
            },
        "Nothing Beats Quality Cast Iron!" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Butcher"],
            "gather" : []
            },
        "Finely Crafted Axe Handle" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Fighter"],
            "gather" : []
            },
        "How to Deal with Scoundrels" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Fighter", "Goblin Strongarm", "Goblin Stone Thrower"],
            "gather" : []
            },
        "Call Forth the Stone God" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Stone Thrower"],
            "gather" : []
            },
        "An Unexpected Collectible" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Strongarm"],
            "gather" : []
            },
        "Baddies in the Field" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Strongarm"],
            "gather" : []
            },
        "Hat-Wearing Rascals" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Fighter"],
            "gather" : []
            },
        "Shadow of the Stars" : {
            "region" : "Urstella Fields",
            "attack" : ["Goblin Shaman", "Goblin Butcher"],
            "gather" : []
            },
        
        # 骇鸟平原
        "A Mysterious Craft" : {
            "region" : "Nesting Grounds",
            "attack" : ["Thick-Billed Terror Bird"],
            "gather" : ["Moon Lantern Flower"]
            },
        "The Source of the River's Pollution" : {
            "region" : "Nesting Grounds",
            "attack" : ["Quillix"],
            "gather" : []
            },
        "Clear Water" : {
            "region" : "Nesting Grounds",
            "attack" : [],
            "gather" : ["Clear Water"]
            },
        "Fashionably Feathered Garments" : {
            "region" : "Nesting Grounds",
            "attack" : ["Feathered Terror Bird"],
            "gather" : []
            },
        "Effects of the Moon Lantern Flower" : {
            "region" : "Nesting Grounds",
            "attack" : ["Quillix"],
            "gather" : ["Moon Lantern Flower"]
            },
        "How to Cook a Great Stew" : {
            "region" : "Nesting Grounds",
            "attack" : ["Headcrusher Terror Bird"],
            "gather" : []
            },
        "Observational Quillix Research" : {
            "region" : "Nesting Grounds",
            "attack" : ["Quillix"],
            "gather" : []
            },

        # 殷红林
        "Giant Spider Hunting" : {
            "region" : "Carmine Forest",
            "attack" : ["Blood Spider", "Lantern Spider"],
            "gather" : []
            },
        "Culling the Clutter" : {
            "region" : "Carmine Forest",
            "attack" : ["Blood Spider", "Toximaw Spider"],
            "gather" : []
            },
        "Preparing Witch's Brew" : {
            "region" : "Carmine Forest",
            "attack" : ["Fanged Boar"],
            "gather" : []
            },
        "The Wealth of the Woods" : {
            "region" : "Carmine Forest",
            "attack" : ["Fanged Boar"],
            "gather" : ["Old Treasure Chest"]
            },
        "A Natural Imbalance" : {
            "region" : "Carmine Forest",
            "attack" : ["Weald Spider", "Lantern Spider"],
            "gather" : []
            },
        "Alleviating Achy Joints" : {
            "region" : "Carmine Forest",
            "attack" : ["Weald Spider"],
            "gather" : []
            },
        "Anonymous Anguished Plea" : {
            "region" : "Carmine Forest",
            "attack" : ["Blood Spider", "Lantern Spider"],
            "gather" : []
            },

    }    
    

    def running_task(map_name, gather_List, attack_List):
        # 如果没有任务信息，返回
        if not gather_List and not attack_List:
            return True
        
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != map_name:
            tl_api.teleport(map_name)
            return
        # 委托任务中采集操作
        if gather_List:
            # print(gather_List)
            k,point=quest_line_list(gather_List)
            if not k:
                print(f"没有{gather_List}的路径，等待作者添加")
                return
            if is_subset(["Old Purification Stone","Purified Branch"],gather_List):
                print("特殊采集")
                def callable():
                    mos = tl_api.get_sorted_list(["Old Purification Stone","Purified Branch"])
                    if mos and tl_api.target_distance(mos[0]) < 2.5:
                        return True
                    return False
                mos = tl_api.get_sorted_list(["Old Purification Stone","Purified Branch"])
                mos2 = tl_api.get_sorted_list(["Purified Branch"])
                if mos2:
                    if tl_api.point_distance(mos2[0].m_x,mos2[0].m_y,mos2[0].m_z,n=3)>300:
                        tl_api.path_move_position(mos2[0].m_x,mos2[0].m_y,mos2[0].m_z,callable)
                        print("到达Purified Branch返回")
                        return
                    tl_api.active_npc("Purified Branch")
                    tl_api.wait_for_active()
                    return

                mos1 = tl_api.get_sorted_list(["Old Purification Stone"])
                if mos:
                    if mos1:
                        for k in tl_api.get_sorted_list(20):
                            if k.m_hateTarget == mos1[0].m_id or k.m_hateTarget == tl_api.af_api.api_GetLocalPlayer().m_id and k.m_hp !=0:
                                tl_api.attack_target(k)
                                print("攻击返回")
                                return
                        if tl_api.point_distance(mos1[0].m_x,mos1[0].m_y,mos1[0].m_z)>200:
                            tl_api.path_move_position(mos1[0].m_x,mos1[0].m_y,mos1[0].m_z,callable)
                            print("到达Old Purification Stone返回")
                            return
                        tl_api.active_npc("Old Purification Stone")
                        tl_api.wait_for_active()
                else:
                    tl_api.path_move_position(-384685.875, 472152.53125, -45849.2578125,callable)
            else:
                print("通用采集")
                gather_item(map_name, gather_List, 10, point)
            return False

        # 委托任务中打怪操作
        if attack_List:
            k,point=quest_line_list(attack_List)
            
            if not k:
                print(f"没有{attack_List}的路径，等待作者添加")
                return
            attack_target(point,attack_List)
            return False

    # 初始化任务信息表
    clear_task_info()

    # 获取 最新 打怪 / 采集 表数据
    get_task_info()

    # 按地图顺序执行任务
    for map, info in task_info.items():
        # print(map, info)
        gather_List = list(set(info["gather_List"]))
        attack_List = list(set(info["attack_List"]))
        print(map, gather_List, attack_List)
        if gather_List or attack_List:
            if not running_task(map, gather_List, attack_List):
                return

    

        


        


    # contract_name = check_contract(quest_table)
    # if not contract_name:
    #     return
    # print(f"执行{contract_name} ")
    # func_name = tl_api.clear_text(contract_name)
    # func = eval(func_name)
    # func()

