import os
import time

from tlapi import TLApi


QUESTPATH = f'{os.getcwd()}\\resource'
def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Kastleton":
            tl_api.teleport("Kastleton")
            return
        tl_api.path_move_position(-485334, 559921, -49616)
        time.sleep(0.2)
        tl_api.active_npc("Half-Hidden Parchment")
        time.sleep(1)
        tl_api.clear_animation("f",esc=False)
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Kastleton":
            tl_api.teleport("Kastleton")
            return
        tl_api.path_move_position(-468231, 569427, -50016)
        time.sleep(0.2)
        tl_api.active_npc("Noss")
        time.sleep(1)
        tl_api.clear_animation("f",esc=False)