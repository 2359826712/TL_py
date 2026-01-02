import math
import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
        return
    
    tl_api.click_keyboard("w")
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Vienta Village Wine Storehouse" and tl_api.find_text("Use Teleport Magic Circle"):
        if not tl_api.path_move_position(-274779.09375, 630330.3125, -47241.60546875): return
        time.sleep(0.1)
        tl_api.active_npc("Simple Teleport Circle", active=True, z=100)
        tl_api.wait_for_active()
        return
        

    def open_TP():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Stonegard Castle", "Vienta Village"):
            tl_api.teleport("Vienta Village")
            return
        if not tl_api.path_move_position(-221068.6875, 708518.625, -31769.89453125): return
        tl_api.active_npc("Waypoint", active=True, z=100)
        time.sleep(2)
        tl_api.clear_animation("esc")
        time.sleep(2)

    def to_office():
        position = {'x': -213608.09375, 'y': 728598.3125, 'z': -30620.958984375}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        tl_api.active_npc("Jacque Hander's Office", active=True, z=100)
        time.sleep(0.5)
        tl_api.clear_chat(1)
        tl_api.clear_animation("esc")

    if n == 1:
        def office():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Jacque Hander's Office":
                return True

        if not tl_api.is_waypoint_open("Stonegard Castle"):
            open_TP()
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Stonegard Castle":
            tl_api.teleport("Stonegard Castle")
        time.sleep(0.5)
        tl_api.path_move_position(-213608.09375, 728598.3125, -30620.958984375, office)
        time.sleep(0.5)
        tl_api.active_npc("Jacque Hander's Office", active=True, z=100)
        time.sleep(0.5)
        tl_api.clear_chat(2)
        time.sleep(3)

    if n == 2:
        if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Stonegard Castle", "Jacque Hander's Office"):
            tl_api.teleport("Stonegard Castle")
            return

        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Jacque Hander's Office":
            to_office()
            time.sleep(2)
            return

        position = {'x': -213617, 'y': 730110, 'z': -30621}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        tl_api.active_npc("Jacque Hander", active=True, z=100)
        time.sleep(0.5)
        tl_api.clear_chat(1)
        tl_api.clear_animation("f")

    if n == 3:
        position = {'x' :-213610.15625, 'y' :729184.6875, 'z' :-30620.88671875}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        tl_api.active_npc("Someone's Ghost", active=True, z=100)
        time.sleep(0.1)
        tl_api.clear_animation("f")

