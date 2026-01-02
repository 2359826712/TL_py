import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'




def execute_tasks(quest_number,tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Kastleton":
            tl_api.teleport("Kastleton")
            return
        tl_api.path_move_position(-488002, 565438, -47676)
        time.sleep(0.5)
        tl_api.active_npc("Cliff Fence")
        time.sleep(0.5)
        tl_api.clear_animation("esc")
