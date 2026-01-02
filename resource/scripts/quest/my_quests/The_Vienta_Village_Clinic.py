import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    def to_Clinic():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Clinic":
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
                tl_api.teleport("Vienta Village")
                return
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
            return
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

    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Clinic":
            to_Clinic()
        else:
            position = {'x': -265603, 'y': 620801, 'z': -42996}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                         tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                         position['z']) > 200:
                if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
                return
            time.sleep(0.2)
            tl_api.active_npc("Leonardas")
            time.sleep(0.8)
            tl_api.clear_chat(2)
            tl_api.clear_animation("f")

    if n == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Clinic":
            to_Clinic()
        else:
            point = [
                [-263802, 619447, -42989],
                [-264997, 618709, -42989],
                [-265058, 618807, -42990],
            ]
            for k in range(0, len(point)):
                if not tl_api.path_move_position(point[k][0], point[k][1], point[k][2]): return
                if k == 0:
                    time.sleep(0.2)
                    tl_api.active_npc("Plague-Stricken Adult")
                    time.sleep(0.8)
                    tl_api.clear_chat(2)
                    tl_api.clear_animation("f")
                elif k == 1:
                    time.sleep(0.2)
                    tl_api.active_npc("Plague-Stricken Youth")
                    time.sleep(0.8)
                    tl_api.clear_chat(2)
                    tl_api.clear_animation("f")
                elif k == 2:
                    time.sleep(0.2)
                    tl_api.active_npc("Plague-Stricken Woman")
                    time.sleep(0.8)
                    tl_api.clear_chat(2)
                    tl_api.clear_animation("f")
            pass

    if n == 4:
        position = {'x': -265557, 'y': 620803, 'z': -42996}
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Clinic":
            to_Clinic()
            time.sleep(0.5)
            return

        if len(tl_api.map.API_FindPath(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z'])) == 0:
            tl_api.teleport("Vienta Village")
            time.sleep(0.5)
            return
        
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                        tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                        position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return

        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Vienta Village Clinic":
            time.sleep(0.2)
            tl_api.active_npc("Leonardas")
            time.sleep(0.8)
            tl_api.clear_chat(2)
            tl_api.clear_animation("f")
        else:
            to_Clinic()

    if n == 5:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Clinic":
            to_Clinic()
        else:
            position = {'x': -264512, 'y': 619078, 'z': -42989}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                         tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                         position['z']) > 200:
                if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
                return
            time.sleep(0.2)
            tl_api.active_npc("Clinic Door")
            time.sleep(0.8)
            tl_api.clear_chat(2)
            tl_api.clear_animation("f")
