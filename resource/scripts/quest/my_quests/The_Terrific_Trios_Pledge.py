# -*- coding: utf-8 -*-
import time
from tlapi import TLApi
def execute_tasks(quest_number, tl_api:TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
                tl_api.teleport("Vienta Village")
                return
            target = tl_api.get_sorted_list("Old Flag")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-261992.15625, 610718.25, -43391.60546875, None)
                time.sleep(0.5)
            tl_api.active_npc("Old Flag")
            tl_api.clear_chat(3)

    elif quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
                tl_api.teleport("Vienta Village")
                return
            target = tl_api.get_sorted_list("Infinity Wheel")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-261837.71875, 610464.375, -43387.296875, None)
                time.sleep(0.5)
            tl_api.active_npc("Infinity Wheel")
            time.sleep(1)
            tl_api.clear_animation("esc")
    pass

