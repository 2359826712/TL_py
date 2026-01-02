from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):

    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
        return
    
    # 装备列表
    item_list = [
        ("Marianne", "Accessories", "Bracelet", "Bracelet of Revitalization"),#手镯
        ("Rachel", "Armor", "Head", "Blackened Plate Helmet"),#头盔
        ("Rachel", "Armor", "Feet", "Augmented Leather Boots"),#鞋子
        ("Rachel", "Armor", "Cloak", "Cloak of Battle"),#披风
    ]
    
    # 判断是否需要去做装备
    def need_craft():
        for k, v in enumerate(item_list):
            if not tl_api.item_is_got(v[3]):
                return True
        return False
    
    # 判断装备是否穿戴
    def item_equipment():
        for k in item_list:
            if not tl_api.is_equipment(k[3]):
                return False
        return True
           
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
        "Guardian Warblade" : 5,
        "Blackened Plate Helmet" : 4,
        "Cloak of Battle" : 4,
        "Ironclad Plate Cuirass" : 4,
        "Ironclad Plate Greaves" : 4,
        "Ironclad Plate Gauntlets" : 4,
        "Augmented Leather Boots" : 4,
        "Necklace of Endurance" : 4,
        "Bracelet of Revitalization" : 4,
        "Rutaine's Ring of Wonder" : 3,
        "Ring of Impact" : 4,
        "Belt of Meditation" : 4,
    }
    tl_api.strengthen_equipment(upgrade_list)

    # 强化技能
    sk_list = {
        "DaVinci's Courage" : 6,
        "Nature's Blessing" : 6,
        "Valiant Brawl" : 6,
        "Stunning Blow" : 6,
        "Death Blow" : 6,

        "Robust Constitution" : 6,
        "Vital Force" : 6,
        "Cold Warrior" : 5,
        # "Victor's Morale" : 10
    }
    # tl_api.skill_update(sk_list)


    # 传送区域
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
        tl_api.teleport("Vienta Village")
        return

    if quest_number == 1:

        point = [
            [-262855.28125, 616685.375, -43133.70703125],
            [-268429.75, 617687.75, -42689.6328125],
            ]

        if tl_api.point_distance(*point[1]) > 200:
            for k in point:
                tl_api.path_move_position(*k)
            return
         
        tl_api.active_npc("Suspicious Peddler", active=True, z=200)

