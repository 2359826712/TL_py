# -*- coding: utf-8 -*-

from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        def active_waypoint():
            tl_api.path_move_position(-188731.75, 490160, -35829.875)
            tl_api.active_npc('Waypoint')
            time.sleep(1.5)
            tl_api.clear_animation("esc")
        if not tl_api.af_api.api_GetLocalPlayer():
            return
        if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            if not tl_api.is_waypoint_open("Grayclaw Forest"):
                # 如果在哪些地图，可以不用传送，直接跑
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Grayclaw Forest", "The Raging Wilds"):
                    active_waypoint()
                    return
                tl_api.teleport("The Raging Wilds")  # 传送最近的传送点
                time.sleep(1)
                return
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Grayclaw Forest":
                tl_api.teleport("Grayclaw Forest")
                time.sleep(1)
                return
            target = tl_api.get_sorted_list("Gustav")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2 and not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                point = [
                    [-190012.34375, 488579.53125, -36057.6875],
                    [-153928.546875, 469995.8125, -34838.4453125]
                ]
                fp = tl_api.format_point(point)
                a = tl_api.get_nearest_point(fp)
                for k in range(a, len(fp)):
                    if tl_api.path_move_position(fp[k].x, fp[k].y, fp[k].z) == False: return
            tl_api.active_npc("Gustav", active=True, z=200)
            time.sleep(1)
        tl_api.clear_animation("f")