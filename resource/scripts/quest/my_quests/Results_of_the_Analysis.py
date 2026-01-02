# -*- coding: utf-8 -*-
import time
from tlapi.tlapi import TLApi

def execute_tasks(quest_number, tl_api:TLApi):

    if quest_number == 1:

        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Carmine Forest":
                tl_api.teleport("Carmine Forest")
                return
            if tl_api.point_distance(-303038.5625, 514329.5, -47225.9765625,n=3) > 200:
                point = [
                    [-301926.40625, 513196.5, -47234.87890625],
                    [-303038.5625, 514329.5, -47225.9765625],
                    ]
                for p in point:
                    tl_api.path_move_position(*p)
                time.sleep(0.5)
                return
            tl_api.active_npc("Rutaine")
            tl_api.clear_chat(2)
            time.sleep(0.5)
            tl_api.clear_animation("f")
        pass