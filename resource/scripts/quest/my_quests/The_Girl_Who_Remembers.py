import time
from tlapi import TLApi



# print(f'主线任务：【The Girl Who Remembers】---{1}')


def execute_tasks(n, tl_api: TLApi):
    green_list = {
        "Sniper Longbow" : 2,
        "Arcane Staff" : 3,
        "Manasteel Sword" : 4,
        "Watchkeeper Blade" : 6,
        "Utility Daggers" : 7,
        "Inquisition Rod" : 8,
        "Combat Halberd" : 9,
        }
        
    # 切换长弓为主手武器
    tl_api.change_weaponindex(1)
    
    # 传送
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != 'Kastleton':
        tl_api.teleport('Kastleton')
        time.sleep(2)
        return
    
    # 领取奖励
    if not tl_api.item_is_got("Forgotten Tricorne"):
        tl_api.receive_the_reward(0, 2)
        return
    if not tl_api.is_equipment("Forgotten Tricorne"):
        tl_api.wear_equipment("Forgotten Tricorne", tl_api.af_api.api_GetLocalPlayer().m_weaponIndex)
        return
    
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

        if tl_api.point_distance(-465374.1875, 566505, -49998.09765625) > 250:
            tl_api.path_move_position(-465374.1875, 566505, -49998.09765625)
            return

        tl_api.active_npc('Soiri') #2
        time.sleep(1)
        tl_api.clear_animation('f')





