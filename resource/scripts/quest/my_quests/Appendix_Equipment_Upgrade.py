import time
from tlapi import TLApi
def execute_tasks(n,tl_api: TLApi):
    # print(f"附录任务：【Appendix ▶ Equipment Upgrade】---{n}")
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton":
        tl_api.teleport("Kastleton")
        return
    
    green_list = {
        "Sniper Longbow" : 2,
        "Arcane Staff" : 3,
        "Manasteel Sword" : 4,
        "Watchkeeper Blade" : 6,
        "Utility Daggers" : 7,
        "Inquisition Rod" : 8,
        "Combat Halberd" : 9,
        }

    # 判断副手装备
    item_name = tl_api.get_second_weapon_name("green")
    if not tl_api.item_is_got(item_name):
        index = green_list[item_name]
        tl_api.receive_the_reward(1, index)
        return
    if not tl_api.is_equipment(item_name):
        tl_api.wear_equipment(item_name, 1)
        return

    if n==1:
        point=[-466384.125, 571483.375, -50016.71484375]

        if tl_api.point_distance(*point)>250:
            tl_api.path_move_position(*point)
            return
        print("===对话Melki===")
        tl_api.active_npc("Melki") #2
        tl_api.click_keyboard('f')
        time.sleep(1)
        tl_api.clear_animation('f')

    if n==2:
        tl_api.click_keyboard("w")
        print("===强化绿色武器===")
        tl_api.change_weaponindex(1)

        item_name = tl_api.get_second_weapon_name("green")
        tl_api.strengthen_equipment({item_name : 1})