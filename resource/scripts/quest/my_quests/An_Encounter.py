import os
import time

from tlapi import TLApi


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        point = [
            [-400364.09375, 548843.6875, -46766.05078125],
            [-401566.875, 551194, -46776.89453125],
        ]
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Urstella Fields":
            tl_api.teleport("Urstella Fields")
            return
        if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.list_move(point)
            time.sleep(1)
            for k in range(3):
                if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    break
                tl_api.active_npc("Henson")
                time.sleep(1)
        if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.teleport("Starlight Observatory Ruins")
            time.sleep(1)
            return
        tl_api.clear_animation('f',esc=False)
