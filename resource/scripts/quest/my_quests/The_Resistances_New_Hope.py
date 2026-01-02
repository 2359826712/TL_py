# -*- coding: utf-8 -*-
import time
from tlapi import TLApi

def execute_tasks(quest_number, tl_api:TLApi):

    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
                tl_api.teleport("Vienta Village")
                time.sleep(1)
                return
            target = tl_api.get_sorted_list("Sophia")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-262019.140625, 609930.4375, -43388.7109375, None)
                time.sleep(0.5)
            tl_api.active_npc("Sophia")
            time.sleep(1)
            tl_api.clear_animation("f")
            # if tl_api.find_text("Exit Game"):
            #     tl_api.click_keyboard("esc")
    pass
