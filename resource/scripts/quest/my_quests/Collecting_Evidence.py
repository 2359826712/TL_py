import os
import time

from tlapi import TLApi
from quest.my_quests import ContractQuest

QUESTPATH = f'{os.getcwd()}\\resource'
def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Urstella Fields" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            return
        point = [
            [-339743.90625, 553190.1875, -40954.10546875],
            [-342765.21875, 550848.75, -42268.4140625],
            [-356682.90625, 559375.25, -45878.1796875],
            [-361715.875, 554954.8125, -45837.9609375],
            [-363115.1875, 552848.5, -45858.71875],  # 8 第一个怪物点
        ]
        tl_api.list_move(point)
        monster=tl_api.get_sorted_list("Goblin Shaman")
        if monster:
            tl_api.attack_target(monster[0])
            if tl_api.af_api.api_GetLocalPlayer().m_hp==0:
                return
            tl_api.hit_hatred_monster()
        else:
            print("等 待 怪 物 刷 新 . . .")
            tl_api.hit_hatred_monster()
            time.sleep(2)
            return
    if quest_number == 2:
        point = [
            [-342169.84375, 556148.0625, -40192.57421875],
            [-362430.4375, 554217.4375, -45866.03515625],
        ]
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Urstella Fields" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            return
        tl_api.list_move(point)
        monster=tl_api.get_sorted_list("Goblin Ritual Tools")
        if monster:
            tl_api.attack_target(monster[0])
            if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                return
        tl_api.hit_hatred_monster()