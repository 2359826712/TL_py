from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
        tl_api.teleport("Vienta Village")
        return
    
    if quest_number == 1:
        point = [-288513.34375, 619725.8125, -47686.91015625]

        if tl_api.point_distance(*point) > 200:
            tl_api.path_move_position(*point)
            return
        
        tl_api.active_npc("Henderson", z=200)
        time.sleep(1)
        tl_api.clear_animation("f")
        time.sleep(1)
    