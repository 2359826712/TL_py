import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        point = [
            [-342457.40625, 555562.125, -40191.6015625],
            [-346946.25, 541410.625, -46404.05859375],
            [-350544.625, 536666.9375, -47384.6171875],
            [-352510.9375, 535929.0, -47377.015625],
        ]
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Starlight Observatory Ruins","Carmine Forest"):
            tl_api.teleport("Starlight Observatory Ruins")
            return
        tl_api.list_move(point)
        time.sleep(1)
        tl_api.active_npc("Ruffello")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Starlight Observatory Ruins","Carmine Forest"):
            tl_api.teleport("Starlight Observatory Ruins")
            return
        tl_api.path_move_position(-351922.0625, 536458.3125, -47402.08203125)
        time.sleep(0.5)
        tl_api.active_npc("Eivo")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)