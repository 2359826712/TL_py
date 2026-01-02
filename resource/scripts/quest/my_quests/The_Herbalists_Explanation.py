import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Golden Rye Pastures":
            tl_api.teleport("Golden Rye Pastures")
            pass

        position = {'x': -388132, 'y': 588206, 'z': -49389}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return

        time.sleep(1)
        tl_api.active_npc("Ned")
        time.sleep(1)
        tl_api.clear_animation("f")
        time.sleep(1)

    if n == 2:
        def end_move():
            Mandrake = tl_api.get_sorted_list("Mandrake")
            if Mandrake and tl_api.target_distance(Mandrake[0]) < 2.5:
                return True
            return False
        
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Golden Rye Pastures":
            tl_api.teleport("Golden Rye Pastures")
            return

        if tl_api.point_distance(-385580, 589045, -49514) > 2000:
            tl_api.path_move_position(-385580, 589045, -49514)
            return
        
        time.sleep(1)
        list1 = tl_api.get_sorted_list("Mandrake")
        if list1:
            tl_api.active_npc("Mandrake")
            tl_api.wait_for_active()
            tl_api.attack_target(list1[0])
            # else:
            #     tl_api.path_move_position(list1[0].m_x, list1[0].m_y, list1[0].m_z, end_move)
            #     tl_api.active_npc("Mandrake")
            #     tl_api.wait_for_active()
        return

    if n == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Windhill Shores", "Golden Rye Pastures"):
            tl_api.teleport("Golden Rye Pastures")
            return

        position = {'x': -409396, 'y': 603931, 'z': -51126}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return

        time.sleep(1)
        tl_api.active_npc("Waypoint")
        time.sleep(2)
        tl_api.clear_animation("esc")

    if n == 4:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Windhill Shores":
            tl_api.teleport("Windhill Shores")

        position = {'x': -410853, 'y': 604928, 'z': -51129}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        time.sleep(1)
        tl_api.active_npc("Wilson")
        time.sleep(1)
        tl_api.clear_animation("f")
