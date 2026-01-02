# -*- coding: utf-8 -*-
import time
from tlapi import TLApi


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
                    tl_api.teleport("Starlight Observatory Ruins")
                    return
                target = tl_api.get_sorted_list("Ashien")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-343102.78125, 555113.0625, -40173.1015625, None)
                    time.sleep(0.5)
            tl_api.active_npc("Ashien")
            time.sleep(1)
            tl_api.clear_animation("f")
        pass
    elif quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
                    tl_api.teleport("Starlight Observatory Ruins")
                    return
                tl_api.path_move_position(-343136.8125, 555605.5, -40167.3515625, None)
                time.sleep(0.3)
                tl_api.active_npc("",z=100)
                time.sleep(1)
            tl_api.clear_animation("f")
        pass
    elif quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
                    tl_api.teleport("Starlight Observatory Ruins")
                    return
                target = tl_api.get_sorted_list("Ashien")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-343102.78125, 555113.0625, -40173.1015625, None)
                    time.sleep(0.5)
            tl_api.active_npc("Ashien")
            time.sleep(1)
            tl_api.clear_animation("f")
        pass
    elif quest_number == 4:

        item_list = [
            ("Rachel", "Armor", "Legs", "Ironclad Plate Greaves"),
            ("Rachel", "Armor", "Hands", "Ironclad Plate Gauntlets"),
            ("Marianne", "Accessories", "Band", "Ring of Impact"),
            ("Marianne", "Accessories", "Belt", "Belt of Meditation"),
        ]

        # 判断是否需要去做装备
        def need_craft():
            for k,v in enumerate(item_list):
                if not tl_api.item_is_got(v[3]):
                    return True
            return False
        
        # 判断装备是否穿戴
        def item_equipment():
            for k in item_list:
                if not tl_api.is_equipment(k[3]):
                    return False
            return True
        
        # ==================================执行逻辑==========================
        # 制作装备
        if need_craft():
            for k in item_list:
                if not tl_api.item_is_got(k[3]):
                    tl_api.make_equipment(*k)
                    time.sleep(1)
            return
    
        # 穿戴装备
        if not item_equipment():
            for k in item_list:
                if not tl_api.is_equipment(k[3]):
                    tl_api.wear_equipment(k[3], tl_api.af_api.api_GetLocalPlayer().m_weaponIndex)
                    time.sleep(1)
            return

        # 强化装备
        upgrade_list ={
            "Guardian Warblade" : 2,
            "Ironclad Plate Cuirass" : 4,
            "Belt of Meditation" : 3,
        }
        tl_api.strengthen_equipment(upgrade_list)

        # 传送区域
        if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Starlight Observatory Ruins", "Taedal's Tower"):
            tl_api.teleport("Starlight Observatory Ruins")
            time.sleep(1)
            return
        
        # 是否任务地图
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Taedal's Tower":
            # 加属性点
            tl_api.add_attribute_points(1)
            time.sleep(1)
            tl_api.path_move_position(-343136.8125, 555605.5, -40167.3515625)
            time.sleep(0.3)
            tl_api.active_npc("",active=True,z=100)
            # tl_api.af_api.api_FacingCoordinates(-343615.8125, 555826.75, -40055.3203125)
            time.sleep(1)
            # tl_api.clear_chat(2)
            if tl_api.find_text("Secret Dungeons") and tl_api.find_text("Taedal's Tower") and tl_api.find_text("Gate of Infinity"):
                print("已进入塔的选择界面")
                if tl_api.find_text("Floor 1 Charging Gatekeeper", 1):
                    time.sleep(0.5)
                    if tl_api.find_text("Enter", 1):
                        time.sleep(0.5)
                        for k in range(10):
                            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Taedal's Tower":
                                break
                            time.sleep(1)
            return

        # 切换武器形态
        tl_api.change_weaponindex(0)
        
        # 攻击怪物
        list = tl_api.get_sorted_list('Chief Orc Gatekeeper')
        if list:
            tl_api.attack_target(list[0])

    elif quest_number == 5:

        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("B")
            time.sleep(1)
            return
        target = tl_api.get_sorted_list("Ashien")
        if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
            tl_api.path_move_position(-343102.78125, 555113.0625, -40173.1015625)
        tl_api.active_npc("Ashien")
        time.sleep(1)
        tl_api.clear_animation("f")
