# -*- coding: utf-8 -*-
import time
from tlapi import TLApi

def execute_tasks(quest_number, tl_api:TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Nesting Grounds":
                tl_api.teleport("Nesting Grounds")
                return
            target = tl_api.get_sorted_list("Chief Terror Bird Corpse")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-322163.5, 568160, -44798.1875, None)
            tl_api.active_npc("Chief Terror Bird Corpse")
            tl_api.clear_chat(4)
            tl_api.click_keyboard("w")
