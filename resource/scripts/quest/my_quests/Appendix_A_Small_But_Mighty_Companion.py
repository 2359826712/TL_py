import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Kastleton":
            tl_api.teleport("Kastleton")
            return
        point = [
            [-466004.28125, 570878.5, -50016.60546875],
            [-467717.25, 568900.1875, -50016.609375],
        ]
        tl_api.list_move(point)
        time.sleep(1)
        tl_api.active_npc("Adventurer Pro Percy")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)