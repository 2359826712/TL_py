import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")

    def move(x, y, z):
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, x, y, z) > 200:
            if not tl_api.path_move_position(x, y, z): return
            time.sleep(0.1)
        return True

    def in_base():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Canina Village", "Talon Guild Base"):
            tl_api.teleport("Canina Village")
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Talon Guild Base":
            position = {'x': -119124.015625, 'y': 477404.09375, 'z': -33636.75}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                         tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                         position['z']) > 200:
                if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
                # return
            tl_api.active_npc("Talon Guild Base")
            time.sleep(2)
            tl_api.clear_chat(2)
            tl_api.clear_animation("f")
            return False
        return True

    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Talon Guild Base":
            in_base()
            return
        if not move(-118564.03125,478513.90625,-33632.882): return
        time.sleep(1)
        tl_api.active_npc("Orc Weapon Holder")
        time.sleep(1)
        tl_api.clear_animation("f")
        time.sleep(2)

    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Talon Guild Base":
            in_base()
            return
        if not move(-118460.3671875,477788,-33634.33984): return
        time.sleep(1)
        tl_api.active_npc("Infinity Wheel")
        time.sleep(1)
        tl_api.clear_animation("esc")
        time.sleep(2)

    if tl_api.find_text("Leave the Talon Guide"):
        tl_api.teleport("B")
