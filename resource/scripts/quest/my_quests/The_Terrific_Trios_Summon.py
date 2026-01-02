# -*- coding: utf-8 -*-
import time
from tlapi import TLApi
def execute_tasks(quest_number, tl_api:TLApi):

    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
                tl_api.teleport("Starlight Observatory Ruins")
                return
            def my_mz():
                if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>abs(-40284.53125):
                    return True
                return False
            

            if tl_api.point_distance(-341584.21875, 554185.75, -40184.53125,n=1) > 200:
                # tl_api.teleport("Starlight Observatory Ruins")
                # time.sleep(1)
                if not tl_api.move_position(-341584.21875, 554185.75, -40184.53125,my_mz):return
                time.sleep(0.5)
            tl_api.active_npc("Lunar-17")
            # tl_api.clear_chat(2)
            time.sleep(0.5)
            tl_api.clear_animation("f")
    pass