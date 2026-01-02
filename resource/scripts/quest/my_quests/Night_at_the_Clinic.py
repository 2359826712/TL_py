import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    def to_Clinic():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Clinic" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
            tl_api.teleport("Vienta Village")
        position = {'x': -264298, 'y': 618737, 'z': -42986}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                     position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        time.sleep(0.2)
        tl_api.active_npc("Vienta Village Clinic")
        time.sleep(2)
        tl_api.clear_animation("esc")

    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
            tl_api.teleport("Vienta Village")
        position = {'x': -262008, 'y': 609915, 'z': -43389}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        time.sleep(0.2)
        tl_api.active_npc("Sophia")
        time.sleep(0.5)
        tl_api.clear_chat(2)
        tl_api.clear_animation("f")

    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Clinic":
            to_Clinic()
        else:
            position = {'x': -264555, 'y': 619081, 'z': -42989}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
                if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
                return
            time.sleep(0.2)
            mos = tl_api.get_sorted_list("Vanfeld")
            if mos:
                tl_api.attack_target(mos[0])
            time.sleep(0.5)
            tl_api.clear_chat(2)
            tl_api.clear_animation("esc")

    if n == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Clinic":
            to_Clinic()
        else:
            p_list = [
                [-265609, 620261, -42995],
                [-266244, 620343, -42996],
            ]
            p_list = tl_api.format_point(p_list)
            a = tl_api.get_nearest_point(p_list)
            for k in range(a, len(p_list)):
                
                time.sleep(0.2)
                if k == 0:
                    if tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z) == False: return
                    tl_api.active_npc("Veil")
                    time.sleep(2)
                    tl_api.clear_chat(1)
                    tl_api.clear_animation("f")
                if k == 1:
                    if tl_api.path_move_position(p_list[k].x, p_list[k].y, p_list[k].z) == False: return
                    tl_api.active_npc("Leonardas's Journal", z=200)
                    


    if n == 4:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        
        position = [-264621, 619187, -42990]
        if tl_api.point_distance(*position, n=3) > 200:
            tl_api.path_move_position(*position)
            return
        time.sleep(0.2)
        tl_api.active_npc("Clinic Door")
        time.sleep(2)
        tl_api.clear_chat(1)
        tl_api.clear_animation("f")
