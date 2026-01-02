# -*- coding: utf-8 -*-
from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Purelight Hill", "Purelight Tower 1F", "Purelight Tower 2F"):
                tl_api.teleport("Purelight Tower")
                return
            target = tl_api.get_sorted_list("Purified Manastone")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-361457.65625, 486863.53125, -45891.6015625, None)
            tl_api.active_npc("Purified Manastone")
            tl_api.clear_chat(3)
        pass
