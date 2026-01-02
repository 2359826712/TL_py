import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Amitoi House":
            tl_api.mouse_sim_click(910,840,isrange=False)
            return

        if not (tl_api.find_text("Amitoi Expedition") and tl_api.find_text("Laslan") and tl_api.find_text("Stonegard")):
            tl_api.active_npc("Amitoi Expedition Map",active=True,z=200)
            time.sleep(1)
            return

        if tl_api.find_png("other\\dont_show_amitoi.bmp", 1):
            time.sleep(1)
            tl_api.set_game_window()
            time.sleep(1)
            tl_api.mouse_sim_click(502, 185)
            time.sleep(1)
            return
        tl_api.mouse_sim_click(1350,875)

    if quest_number == 2:
        if tl_api.find_text("Amitoi Expedition"):
            tl_api.click_keyboard('esc')
            time.sleep(1)
            return
        
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton":
            tl_api.teleport("B")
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
