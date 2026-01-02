# -*- coding: utf-8 -*-

from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):

    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Canina Village" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Grayclaw Forest":
                tl_api.teleport("Canina Village")
                return
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, -167940.203125, 474348.78125, -34917.05859375) > 200:
                tl_api.path_move_position(-167940.203125, 474348.78125, -34917.05859375, None)
            tl_api.active_npc("Bloodstain")
            tl_api.clear_chat(4)
            pass
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Canina Village" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Grayclaw Forest":
                tl_api.teleport("Canina Village")
                return
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, -170572.0625, 471120.15625, -35470.984375) > 200:
                tl_api.path_move_position(-170572.0625, 471120.15625, -35470.984375, None)
            tl_api.active_npc("Bloodstain")
            tl_api.clear_chat(4)
            pass
    if quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Canina Village", "Grayclaw Forest", "Wolf King Hill"):
                tl_api.teleport("Grayclaw Forest")
                return
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, -176463.09375, 469804.65625, -36236.265625) > 200:
                tl_api.path_move_position(-176463.09375, 469804.65625, -36236.265625, None)
            tl_api.active_npc("Bloodstain")
            tl_api.clear_chat(4)
            pass
    if quest_number == 4:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Canina Village", "Grayclaw Forest", "Wolf King Hill"):
                tl_api.teleport("Grayclaw Forest")
                return
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, -172304.421875, 475538.21875, -36386.80859375) > 200:
                tl_api.path_move_position(-172304.421875, 475538.21875, -36386.80859375, None)
            tl_api.active_npc("Bloodstain")
            tl_api.clear_chat(4)
            pass
    if quest_number == 5:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Canina Village", "Grayclaw Forest", "Wolf King Hill"):
                    tl_api.teleport("Grayclaw Forest")
                    return
                if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, -172812.703125, 477038.8125, -38200.92578125) > 200:
                    tl_api.path_move_position(-172812.703125, 477038.8125, -38200.92578125, None)
                tl_api.active_npc("Lycans' Hall")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("esc")
            pass