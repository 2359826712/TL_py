import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if not tl_api.is_waypoint_open("Sanctuary Oasis"):
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Moonlight Desert","Sanctuary Oasis"):
                tl_api.path_move_position(-132414.125, 575746.5625, -41762.37890625)
                time.sleep(1)
                tl_api.active_npc("Waypoint")
                time.sleep(2)
                tl_api.clear_animation('esc')
                return
            else:
                tl_api.teleport("Moonlight Desert")
                time.sleep(1)
                return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Sanctuary Oasis":
            tl_api.teleport("Sanctuary Oasis")
            return
        tl_api.path_move_position(-139135, 581909, -41154)
        time.sleep(0.5)
        tl_api.active_npc('Kaina')
        time.sleep(0.5)
        tl_api.clear_animation(esc=False)
        time.sleep(2)