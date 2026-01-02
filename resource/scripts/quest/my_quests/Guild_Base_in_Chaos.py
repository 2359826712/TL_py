# -*- coding: utf-8 -*-
from tlapi import TLApi
import time


def execute_tasks(quest_number, tl_api: TLApi):
    def in_base():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Canina Village", "Guild Base"):
            if tl_api.in_dungeon():
                tl_api.teleport("B")
                return
            tl_api.teleport("Canina Village")
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Guild Base":
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                position = {'x' :-112241.0859375, 'y' :486068.96875, 'z' :-32976.859375}
                if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                             tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                             position['z']) > 200:
                    if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
                    # return
                tl_api.active_npc("Guild Base")
                time.sleep(2)
                tl_api.clear_chat(2)
            tl_api.clear_animation("f")
            return False
        return True
    def move(position):
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                     position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
        return
    if quest_number in (1, 2):
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Guild Base":
            in_base()
            return
    if quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Guild Base":
                    in_base()
                    return
                move({'x' :-113377.0625, 'y' :485704.25, 'z' :-32976.28515625})
                time.sleep(3)
                tl_api.active_npc("Clay")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
    if quest_number == 4:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.in_dungeon():
                tl_api.teleport("B")
                return
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Carmine Forest":
                tl_api.teleport("Carmine Forest")
                return