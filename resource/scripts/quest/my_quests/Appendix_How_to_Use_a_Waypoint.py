import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Golden Rye Pastures":
        tl_api.teleport("Golden Rye Pastures")
        return
    
    if n == 1:
        
        if tl_api.find_text("How do you operate the Waypoints?", 1):
            tl_api.clear_animation("f")
            return

        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        
        position = [-431183, 564969, -48664]
        if tl_api.point_distance(*position) > 200:
            tl_api.path_move_position(*position)
            return

        tl_api.active_npc("Ashton")
