from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    
    if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Vienta Village", "Monolith Wastelands"):
        tl_api.teleport("Vienta Village")
        return
    
    if quest_number == 1:
        point = [-266483.0625, 642390.0625, -42244.625]

        if tl_api.point_distance(*point) > 200:
            tl_api.path_move_position(*point)
            return
        
        tl_api.active_npc("Cavane", z=200)
        time.sleep(1)
        tl_api.clear_animation("f")
        time.sleep(1)