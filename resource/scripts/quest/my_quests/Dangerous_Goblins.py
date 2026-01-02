import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            return
        tl_api.path_move_position(-339702.53125, 557344.0625, -40199.33203125)
        tl_api.active_npc("Rubi")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            return
        obj_list = tl_api.get_sorted_list("Waypoint")
        if obj_list:
            if tl_api.target_distance(obj_list[0]) < 20 and obj_list[0].m_id > 0:
                tl_api.path_move_position(-342589.03125, 553172.5625, -40152.234375)
            else:
                tl_api.teleport("Starlight Observatory Ruins")
                return
        time.sleep(1)
        tl_api.active_npc("Waypoint",active=True,z=200)
        time.sleep(2)
        if tl_api.find_text("Would you like to look around Starlight Observatory"):
            tl_api.click_keyboard('y')
            time.sleep(1)
        tl_api.clear_animation('esc')