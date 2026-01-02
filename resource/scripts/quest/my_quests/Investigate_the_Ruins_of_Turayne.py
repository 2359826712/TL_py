# -*- coding: utf-8 -*-
from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        def active_waypoint():
            tl_api.path_move_position(-412830.65625, 455373.5, -52607.55078125)
            tl_api.active_npc('Waypoint')
            time.sleep(1.5)
            tl_api.clear_animation("esc")
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.is_waypoint_open("Ruins of Turayne") == False:
                # 如果在哪些地图，可以不用传送，直接跑
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Purelight Tower 1F", "Purelight Tower 2F", "Purelight Tower", "Purelight Hill", "Ruins of Turayne"):
                    active_waypoint()
                    return
                tl_api.teleport("Purelight Tower")  # 传送最近的传送点
                time.sleep(1)
                return
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Ruins of Turayne":
                tl_api.teleport("Ruins of Turayne")
                time.sleep(1)
            target = tl_api.get_sorted_list("Auguist")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-413996.09375, 455489.5, -52562.23828125, None)
            tl_api.active_npc("Auguist")
            time.sleep(1)
            tl_api.clear_animation("f")
