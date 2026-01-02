import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):

    if quest_number == 1:
        if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Sanctuary Oasis"):
            tl_api.teleport("Sanctuary Oasis")
            return
        tl_api.add_attribute_points(1)
        time.sleep(1)
        tl_api.path_move_position(-129611.890625, 566756.5625, -41666.60546875)
        time.sleep(0.5)
        tl_api.active_npc("Elleia")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)
    if quest_number == 2:
        if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Moonlight Desert"):
            tl_api.teleport("Moonlight Desert")
            return
        tl_api.path_move_position(-168507, 551860, -41307)
        time.sleep(0.5)
        tl_api.active_npc("Grudran")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)
