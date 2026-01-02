import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    def move(x, y, z):
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, x, y, z) > 200:
            if not tl_api.path_move_position(x, y, z): return False
            time.sleep(0.1)
        return True

    def in_base():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Canina Village", "Talon Guild Base"):
            tl_api.teleport("Canina Village")
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Talon Guild Base":
            if not move(-119124, 477404, -33636): return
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
        if not move(-118661.796875, 478581.5625, -33632.8828125):return
        time.sleep(1)
        tl_api.active_npc("Secret Agreement", z=150)
        time.sleep(1)
        tl_api.clear_animation("f")

    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Talon Guild Base":
            in_base()
            return
        if not move(-118093.09375, 477581.65625, -33634.1875):return
        time.sleep(1)
        tl_api.active_npc("Black Book", z=200)
        time.sleep(0.5)
        tl_api.clear_animation("f")

    if n == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Talon Guild Base":
            in_base()
            return
        if not move(-119108.703125, 478312.0625, -33633.08984375):return
        time.sleep(1)
        tl_api.active_npc("Zarek's Desk", z=200)
        time.sleep(1)
        tl_api.clear_animation("f")
