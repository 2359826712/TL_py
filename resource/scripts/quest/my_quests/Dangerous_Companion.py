import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    # 对话剧情处理
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
        return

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
            if not move(-119124.484375, 477404.34375, -33636.73046875): return
            tl_api.active_npc("Talon Guild Base")
            time.sleep(1)
            tl_api.clear_chat(2)
            return

    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Talon Guild Base":
            in_base()
            return

    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Talon Guild Base":
            in_base()
            return
        if not move(-118206.765625,477483.90625,-33634.1875): return
        tl_api.active_npc("Talon")
        time.sleep(2)
        tl_api.clear_animation("f")
    if n == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Talon Guild Base":
            in_base()
            return
        if not move(-118206.765625,477483.90625,-33634.1875): return
        tl_api.active_npc("Zarek")
        time.sleep(2)
        tl_api.clear_animation("f")
