import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'
def contract_quest(tl_api: TLApi):
    # 初始任务信息表
    task_info = {
        "Urstella Fields": {"attack_List": [], "gather_List": []},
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
            for k, v in enumerate(point):
                tl_api.path_move_position(*v, callable)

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
        if "Defeat" in value or "Collect 's" in value or "Collect {0}'s" in value :
            for i in quest_table[name]["attack"]:
                # attack_List.append(i)
                task_info[region]["attack_List"].append(i)

        elif "Collect" in value or "Investigate" in value or value == "" or "Retrieve" in value:
            for i in quest_table[name]["gather"]:
                # gather_List.append(i)
                task_info[region]["gather_List"].append(i)

    # 判断 委托子任务是否完成
    def get_task_info():
        for task in tl_api.af_api.api_GetTasks(1):
            for id, value in enumerate(task.m_ExecutionList):
                if value.Count != value.MaxCount:
                    check_text_attack(task.m_Name, value.Describe)

    # 元素包含匹配
    def element_included(list1, list2):
        return any(elem in list2 for elem in list1)

    # 子集匹配
    def is_subset(subset, superset):
        return set(subset).issubset(set(superset))

    # 获取打怪路径 / 采集路径
    def quest_line_list(name):
        for k, v in line_list.items():
            if element_included(name, k):
                return k, v
        return False

    # 打怪路径 / 采集路径 表
    line_list = {
        # 白熊原
        ("Goblin Stone Thrower", "Goblin Shaman", "Goblin Fighter", "Goblin Strongarm", "Goblin Butcher"): [
            [-387830.0625, 552604.625, -45951.3046875],
            [-375474.84375, 555536.6875, -45944.73046875],
            [-363162.40625, 553833.625, -45866.6015625],
            [-357052.78125, 555222.9375, -45585.10546875],
            [-378792.625, 569466.8125, -47002.53125]
        ],
        ("Sack of Plundered Food", "Goblin Ritual Tool"): [
            [-387830.0625, 552604.625, -45951.3046875],
            [-375474.84375, 555536.6875, -45944.73046875],
            [-363162.40625, 553833.625, -45866.6015625],
            [-357052.78125, 555222.9375, -45585.10546875],
            [-378792.625, 569466.8125, -47002.53125]
        ],
        ("Mana Recording Device"): [
            [-364921.9375, 546385.0, -44776.96484375]
        ],
    }

    # 天文台地区 委托表 {任务名 : 任务地区任务攻击目标，任务采集目标}
    quest_table = {
        # 白熊原
        "Unsettling Weather": {
            "region": "Urstella Fields",
            "attack": [],
            "gather": ["Mana Recording Device"]
        },
        "Wendy's Request": {
            "region": "Urstella Fields",
            "attack": ["Goblin Stone Thrower"],
            "gather": []
        },
        "Shamans' Plot": {
            "region": "Urstella Fields",
            "attack": ["Goblin Shaman", "Goblin Fighter"],
            "gather": []
        },
        "Looted Food": {
            "region": "Urstella Fields",
            "attack": ["Goblin Strongarm", "Goblin Fighter"],
            "gather": ["Sack of Plundered Food"]
        },
        "Destroy the Ritual Tools": {
            "region": "Urstella Fields",
            "attack": ["Goblin Strongarm", "Goblin Fighter"],
            "gather": ["Goblin Ritual Tool"]
        },
        "Nothing Beats Quality Cast Iron!": {
            "region": "Urstella Fields",
            "attack": ["Goblin Butcher"],
            "gather": []
        },
        "Finely Crafted Axe Handle": {
            "region": "Urstella Fields",
            "attack": ["Goblin Fighter"],
            "gather": []
        },
        "How to Deal with Scoundrels": {
            "region": "Urstella Fields",
            "attack": ["Goblin Fighter", "Goblin Strongarm", "Goblin Stone Thrower"],
            "gather": []
        },
        "Call Forth the Stone God": {
            "region": "Urstella Fields",
            "attack": ["Goblin Stone Thrower"],
            "gather": []
        },
        "An Unexpected Collectible": {
            "region": "Urstella Fields",
            "attack": ["Goblin Strongarm"],
            "gather": []
        },
        "Baddies in the Field": {
            "region": "Urstella Fields",
            "attack": ["Goblin Strongarm"],
            "gather": []
        },
        "Hat-Wearing Rascals": {
            "region": "Urstella Fields",
            "attack": ["Goblin Fighter"],
            "gather": []
        },
        "Shadow of the Stars": {
            "region": "Urstella Fields",
            "attack": ["Goblin Shaman", "Goblin Butcher"],
            "gather": []
        },
        "Mystical Dual Axes": {
            "region": "Urstella Fields",
            "attack": ["Goblin Butcher"],
            "gather": []
        },
        "Powerful Ritual Tools": {
            "region": "Urstella Fields",
            "attack": ["Goblin Stone Thrower", "Goblin Strongarm"],
            "gather": ["Goblin Ritual Tools"]
        },
        "Stolen Grain": {
            "region": "Urstella Fields",
            "attack": ["Goblin Stone Thrower","Goblin Butcher"],
            "gather": ["Sack of Plundered Food"]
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
            k, point = quest_line_list(gather_List)
            if not k:
                print(f"没有{gather_List}的路径，等待作者添加")
                return

            print("通用采集")
            gather_item(map_name, gather_List, 10, point)
            return False

        # 委托任务中打怪操作
        if attack_List:
            k, point = quest_line_list(attack_List)

            if not k:
                print(f"没有{attack_List}的路径，等待作者添加")
                return
            attack_target(point, attack_List)
            return False

    # 初始化任务信息表
    clear_task_info()
    # 购买世界树叶
    tl_api.buy_tree_leaves(count=10)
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