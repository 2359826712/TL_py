# -*- coding: utf-8 -*-
from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            def active_waypoint():
                tl_api.path_move_position(-353553.5, 454543.8125, -41400.4765625)
                tl_api.active_npc('Waypoint')
                time.sleep(1.5)
                tl_api.clear_animation("esc")
            if not tl_api.is_waypoint_open("Purelight Tower"):
                # 如果在哪些地图，可以不用传送，直接跑
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Purelight Tower 1F", "Purelight Tower 2F", "Purelight Tower", "Purelight Hill"):
                    active_waypoint()
                    return
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Carmine Forest":
                    tl_api.teleport("Carmine Forest")  # 传送最近的传送点
                time.sleep(1)
                if tl_api.path_move_position(-308249.34375, 497190.8125, -49837.8046875) == False:
                    return
                tl_api.teleport("B")
                time.sleep(1)
                return
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Purelight Tower 1F", "Purelight Tower 2F", "Purelight Tower", "Purelight Hill"):
                tl_api.teleport("Purelight Tower")
                return
            if tl_api.point_distance(-378790.8125, 468243.65625, -46212.36328125) > 9000:
                tl_api.path_move_position(-378790.8125, 468243.65625, -46212.36328125)
            objects = tl_api.get_sorted_list("Contaminated Mitran")
            if objects:
                for obj in objects:
                    tl_api.attack_target(obj)
                    return
        pass
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Purelight Tower 1F", "Purelight Tower 2F", "Purelight Tower","Purelight Hill"):
                tl_api.teleport("Purelight Tower")
                time.sleep(1)
                return
            target = tl_api.get_sorted_list("Dawn Weed")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-353697.375, 485559.96875, -43695.58984375)
            tl_api.active_npc("Dawn Weed")
            tl_api.clear_chat(2)
            time.sleep(1)
