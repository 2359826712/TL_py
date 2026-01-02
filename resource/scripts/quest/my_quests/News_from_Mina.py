import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Windhill Shores":
        tl_api.teleport("Windhill Shores")
        return

    if n == 1:
        position = {'x': -405596, 'y': 650367, 'z': -50963}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return

        time.sleep(1)
        tl_api.active_npc("Mina")
        time.sleep(1)
        tl_api.clear_animation("f")
