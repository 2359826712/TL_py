# -*- coding: utf-8 -*-
import time
from tlapi import TLApi

def execute_tasks(quest_number, tl_api: TLApi):

    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Nesting Grounds":
                tl_api.teleport("Nesting Grounds")
                return
            elif len(tl_api.get_sorted_list("Waypoint")) <= 0 or tl_api.target_distance(tl_api.get_sorted_list("Waypoint")[0]) > 200:
                tl_api.teleport("Nesting Grounds")
                return
            target = tl_api.get_sorted_list("Robert")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-313380, 606225, -42919, None)
                time.sleep(0.5)
            tl_api.active_npc("Robert")
            time.sleep(1)
            tl_api.clear_animation("f")

    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():

            def active_waypoint():
                tl_api.path_move_position(-261403, 612716, -43586)
                time.sleep(0.5)
                tl_api.active_npc('Waypoint')
                time.sleep(1.5)
                tl_api.clear_animation("esc")

            if tl_api.is_waypoint_open("Vienta Village") == False:
                # 如果在哪些地图，可以不用传送，直接跑
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Nesting Grounds", "Vienta Village"):

                    active_waypoint()
                    return
                tl_api.teleport("Nesting Grounds")  # 传送最近的传送点
                time.sleep(1)
                return
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
                tl_api.teleport("Vienta Village")
                return
            target = tl_api.get_sorted_list("Sophia")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 3:
                tl_api.path_move_position(-261979, 609958, -43390, None)
                time.sleep(0.5)
            tl_api.active_npc("Sophia")
            tl_api.clear_chat(2)
            time.sleep(0.5)
            tl_api.clear_animation("f")
    pass
