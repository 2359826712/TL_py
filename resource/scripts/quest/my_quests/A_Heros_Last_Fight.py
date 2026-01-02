import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Kastleton","Blackhowl Plains"):
            tl_api.teleport("Kastleton")
            return
        tl_api.path_move_position(-466964, 540427, -40441)
        time.sleep(0.5)
        tl_api.active_npc("Old Kerosene Pot")
        time.sleep(0.5)
        if tl_api.find_text("It's an oil container that was"):
            tl_api.clear_chat(1)
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Kastleton","Blackhowl Plains"):
            tl_api.teleport("Kastleton")
            return
        tl_api.path_move_position(-465578, 540935, -40446)
        tl_api.active_npc("Infinity Wheel")
        time.sleep(1)
        tl_api.clear_animation("esc")
