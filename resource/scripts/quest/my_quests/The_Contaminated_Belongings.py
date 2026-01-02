import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    # 剧情处理
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
        return
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Vienta Village","Monolith Wastelands"):
        tl_api.teleport("Vienta Village")
        return
    if n == 1:
        
        position = [-256800, 610087, -43941]
        if tl_api.point_distance(*position, n=3) > 200:
            tl_api.path_move_position(*position)
            return

        tl_api.active_npc("Masked Resistance Soldier", active=True, z=100)


    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_castID != 0:
            tl_api.wait_for_active()
            return
        
        position = [-257142, 610217, -43904]
        if tl_api.point_distance(*position, n=3) > 200:
            tl_api.path_move_position(*position)
            return

        tl_api.active_npc("Burlap Sack", active=True, z=100)
  

    if n == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_castID != 0:
            tl_api.wait_for_active()
            return
        
        position = [-256428, 610600, -43947]
        if tl_api.point_distance(*position, n=3) > 200:
            tl_api.path_move_position(*position)
            return
        time.sleep(0.2)
        tl_api.active_npc("Incineration Bonfire", active=True, z=100)


    if n == 4:
        position = [-256730, 610048, -43937]
        if tl_api.point_distance(*position, n=3) > 200:
            tl_api.path_move_position(*position)
            return

        tl_api.active_npc("Sophia", active=True, z=100)

