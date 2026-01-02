from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    # 传送区域
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
        tl_api.teleport("Vienta Village")
        return
    
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f", esc=True)
            return

        p1 = [-288513.34375, 619725.8125, -47686.91015625]

        if tl_api.point_distance(*p1) > 200:
            tl_api.path_move_position(*p1)
            return
        
        tl_api.active_npc("Henderson", active=True, z=200)

    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        
        p2 = [-288513.34375, 619725.8125, -47686.91015625]

        if tl_api.point_distance(*p2) > 200:
            tl_api.path_move_position(*p2)
            return
        
        tl_api.active_npc("Henderson", active=True, z=200)


