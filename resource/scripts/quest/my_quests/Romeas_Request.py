import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):

    #领取奖励
    if not tl_api.item_is_got("Rutaine's Ring of Wonder"):
        print("未找需领取的蓝色戒子: Rutaine's Ring of Wonder")
        tl_api.receive_the_reward(4,8)
        return
    
    #穿戴装备
    if not tl_api.is_equipment("Rutaine's Ring of Wonder"):
        tl_api.wear_equipment("Rutaine's Ring of Wonder", tl_api.af_api.api_GetLocalPlayer().m_weaponIndex)
        time.sleep(0.5)
        return
    
    # 传送区域
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
        tl_api.teleport("Vienta Village")
        return

    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return

        position = [-269206,  610187, -42691]
        if tl_api.point_distance(*position, n=3) > 200:
            tl_api.path_move_position(*position)
            return

        tl_api.active_npc("Romea", active=True, z=100)

