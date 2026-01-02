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
            [-466735.8125, 570099.8125, -50008.78515625],
            [-471406.59375, 569990, -49622],
            [-476360.78125, 568186.5, -49606.0859375],

        ]
        tl_api.list_move(point)
        tl_api.active_npc("Marianne")
        time.sleep(1)
        if tl_api.find_text("I would like to craft accessories."):
            tl_api.find_text("I would like to craft accessories.", 1)
            time.sleep(1)
            tl_api.clear_animation("f")
