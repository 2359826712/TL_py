from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        # 传送最近的传送点
        map = ["Titanreach Ruins", "Stonegard Castle", "Abandoned Stonemason Town"]
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in map:
            tl_api.teleport("Stonegard Castle")
            return
        
        # 剧情处理
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("esc")
            return
        
        # 超范围移动
        point = [-206538.5625, 660302.125, -33191.296875]
        if tl_api.point_distance(*point) > 200:
            tl_api.path_move_position(*point)
            return
        
        # 交互目标
        tl_api.active_npc("Waypoint")
