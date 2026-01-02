# -*- coding: utf-8 -*-
import time
from tlapi import TLApi

def execute_tasks(quest_number, tl_api:TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
                tl_api.teleport("Starlight Observatory Ruins")
                time.sleep(1)
                return
            target = tl_api.get_sorted_list("Resistance Monument")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-337978.625, 556604.75, -40634.87109375, None)
                time.sleep(0.5)
            tl_api.active_npc("Resistance Monument",active=True,z=100)
            time.sleep(1)
            tl_api.clear_chat(5)
            return
            

    elif quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
                tl_api.teleport("Starlight Observatory Ruins")
                time.sleep(1)
                return
            target = tl_api.get_sorted_list("Infinity Wheel")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 3:
                tl_api.path_move_position(-341549.25, 558200.375, -40306.77734375, None)
                time.sleep(0.5)
                return
            tl_api.active_npc("Infinity Wheel",active=True,z=100)
            time.sleep(1)
            tl_api.clear_animation("esc")
    pass
