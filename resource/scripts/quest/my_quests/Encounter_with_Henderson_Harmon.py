from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    # 区域传送
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
        tl_api.teleport("Vienta Village")
        return
    
    tl_api.change_weaponindex(0)  

    if quest_number == 1:
        point = [-288513.34375, 619725.8125, -47686.91015625]
        
        # 剧情处理
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        
        # 超范围移动
        if tl_api.point_distance(*point) > 200:
            way = tl_api.get_sorted_list("Waypoint")
            if not way:
                tl_api.teleport("Vienta Village")
                return
            elif tl_api.target_distance(way[0]) > 30:
                tl_api.teleport("Vienta Village")
                return
            tl_api.path_move_position(*point)
            return
        
        # 交互目标
        tl_api.active_npc("Henderson", active=True, z=200)




    