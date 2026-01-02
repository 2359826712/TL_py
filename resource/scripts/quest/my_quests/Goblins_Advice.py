import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        point = [
            [-342531.21875, 555880.8125, -40185.52734375],
            [-341353.84375, 556554.9375, -40316.6015625],
            [-339702.53125, 557344.0625, -40199.33203125],
        ]
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            return
        tl_api.list_move(point)
        tl_api.active_npc("Rubi")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)