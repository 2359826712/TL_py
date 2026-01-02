# -*- coding: utf-8 -*-
import time
from tlapi import TLApi


def execute_tasks(quest_number, tl_api:TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            time.sleep(1)
            return
        if tl_api.point_distance(-337958.5, 552700.4375, -36492.07421875, n=3) < 200:
            tl_api.teleport("Starlight Observatory Ruins")
            time.sleep(1)
            return
        target = tl_api.get_sorted_list("Ariella")
        if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
            tl_api.path_move_position(-344695.9375, 557484.1875, -40193.14453125, None)
            time.sleep(0.5)
        tl_api.active_npc("Ariella")
        time.sleep(1)
        tl_api.clear_animation("f")

