import os
import time

from tlapi import TLApi
from quest.my_quests import ContractQuest

QUESTPATH = f'{os.getcwd()}\\resource'
def execute_tasks(quest_number, tl_api: TLApi):
    if tl_api.af_api.api_GetTasks(1):
        ContractQuest.contract_quest(tl_api)
        return
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            time.sleep(1)
            return
        tl_api.path_move_position(-342238.875, 559787.4375, -40189.4296875)
        tl_api.active_npc("Ilira")
        time.sleep(1)
        if tl_api.find_text("I've completed the contract.",1):
            time.sleep(0.5)
            tl_api.clear_animation("f",esc=False)
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton":
            tl_api.teleport("Kastleton")
            time.sleep(1)
            return
        tl_api.path_move_position(-468251, 568577, -50016)
        time.sleep(0.2)
        tl_api.active_npc("Kail")
        time.sleep(1.5)
        while tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            if tl_api.find_text("Contract Coin Merchant"):
                time.sleep(1)
                tl_api.click_keyboard("esc")
            else:
                tl_api.click_keyboard("f")
                time.sleep(0.2)
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                break
        tl_api.clear_animation("esc",esc=False)
    if quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton":
            tl_api.teleport("Kastleton")
            time.sleep(1)
            return
        tl_api.path_move_position(-468251, 568577, -50016)
        time.sleep(1)
        tl_api.active_npc("Kail")
        time.sleep(1)
        if tl_api.find_text("Quality Rubrix Ore"):
            time.sleep(0.5)
            tl_api.find_text("Quality Rubrix Ore",1)
            time.sleep(1)
            tl_api.mouse_sim_click(1455,870, isrange=False)
        tl_api.clear_animation("esc",esc=False)
