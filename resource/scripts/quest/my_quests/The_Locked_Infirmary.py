import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    def move(x, y, z):
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, x, y, z) > 200:
            if not tl_api.path_move_position(x, y, z): return
            time.sleep(0.1)
        return True

    def KastletonInfirmary():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton Infirmary":

            if not tl_api.path_move_position(-464988.46875, 565209.875, -50023.0625): return
            point = [
                [-465017.09375, 563206.8125, -50016.60546875],
                [-466377.6875, 562970.0625, -50016.60546875],
                [-466402.8125, 562538.4375, -50007.8828125],
                [-465162.21875, 562547.625, -49811.9765625],
                [-465164, 562054, -49636],
            ]
            point = tl_api.format_point(point)
            for k in range(0, len(point)):
                print(k)
                if not tl_api.path_move_position(point[k].x, point[k].y, point[k].z): return
            move(-465164, 562054, -49636)
            time.sleep(0.1)
            tl_api.active_npc("Kastleton Infirmary")
            time.sleep(2)
            tl_api.clear_animation("f")

    if n == 1:
        position = {'x': -465167, 'y': 562050, 'z': -49636}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return

        time.sleep(0.1)
        tl_api.active_npc("Kastleton Infirmary")




        time.sleep(0.1)
        tl_api.clear_animation("f")

    if n == 2:
        KastletonInfirmary()
        tl_api.clear_animation("esc")
        position = {'x': -464978, 'y': 561469, 'z': -49637}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return

        time.sleep(0.1)
        tl_api.active_npc("Martinay")
        time.sleep(0.1)
        tl_api.clear_animation("f")


    if n == 3:
        KastletonInfirmary()
        position = {'x': -465179.25, 'y': 561778.375, 'z': -49637.1953125}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return

        time.sleep(0.1)
        tl_api.active_npc("Kastleton Infirmary")
        time.sleep(0.1)
        tl_api.clear_animation("f")
