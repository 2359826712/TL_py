import os
import time

from tlapi import TLApi
from quest.my_quests import ContractQuest

QUESTPATH = f'{os.getcwd()}\\resource'
def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        while True:
            if tl_api.is_game_disconnected():
                return
            # if not tl_api.find_png("Classic_mode.bmp") and not tl_api.find_png("Classic_mode_1.bmp") :
            #     tl_api.click_keyboard("v")
            if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                print("委托任务死亡")
                return
            if tl_api.af_api.api_GetTasks(1):
                ContractQuest.contract_quest(tl_api)
            else:
                print("任务完成")
                break