import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Sanctuary Oasis"):
        tl_api.teleport("Sanctuary Oasis")
        return
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation(esc=False)
        return
    if quest_number == 1:
        tl_api.path_move_position(-137733, 582757, -41146)
        time.sleep(0.5)
        tl_api.active_npc("Lukas")
        time.sleep(1)
    if quest_number == 2:
        tl_api.path_move_position(-141796, 577894, -41632)
        time.sleep(0.5)
        tl_api.active_npc("Carton")
        time.sleep(1)
    if quest_number == 3:
        tl_api.path_move_position(-137145, 579538, -41740)
        time.sleep(0.5)
        tl_api.active_npc("Norman")
        time.sleep(1)
    if quest_number == 4:
        tl_api.path_move_position(-132127, 579123, -41755)
        time.sleep(0.5)
        tl_api.active_npc("Abigail")
        time.sleep(1)