from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    # 剧情处理
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
        return
    
    # 传送区域
    map = ["Vienta Village", "Monolith Wastelands"]
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in map:
        tl_api.teleport("Vienta Village")
        return
    
    npc = tl_api.get_sorted_list("Henderson")
    if npc and tl_api.target_distance(npc[0]) < 5:
        tl_api.teleport("Vienta Village")
        return
    
    if quest_number == 1:
        point = [-266483.0625, 642390.0625, -42244.625]

        if tl_api.point_distance(*point) > 200:
            tl_api.path_move_position(*point)
            return
        
        tl_api.active_npc("Cavane", active=True, z=200)


