# -*- coding: utf-8 -*-
from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):
    def is_Disconnected():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Clay's Office":
            if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
                tl_api.teleport("Purelight Tower")
                return False
            target = tl_api.get_sorted_list("Clay's Office")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-357451.875, 457265.3125, -39848.859375, None)
                return False
            tl_api.active_npc("Clay's Office")
            time.sleep(1)
            tl_api.clear_animation("f")
            return False
        return True
    
    if not is_Disconnected():
        return

    if quest_number == 1:
        
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in "Clay's Office":
                if tl_api.point_distance(-358496.09375, 457408.25, -39848.859375) > 200:
                    tl_api.path_move_position(-358496.09375, 457408.25, -39848.859375)
                    time.sleep(0.5)
                tl_api.active_npc("Clay")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
        pass
    if quest_number == 2:
        
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in "Clay's Office" and not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Magic Communication Device")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-358259.28125, 457775.34375, -39847.30078125, None)
                tl_api.active_npc("Magic Communication Device")
                tl_api.clear_chat(3)
                time.sleep(1)
            tl_api.clear_animation("f")
        pass
    if quest_number == 3:
        if tl_api.in_dungeon():

            tl_api.teleport("B")