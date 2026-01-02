import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    def search_UI_list(lists):
        for k in range(len(lists)):
            if tl_api.find_text(lists[k]):
                return k

    def move(x, y, z):
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, x, y, z) > 200:
            if not tl_api.path_move_position(x, y, z): return
            time.sleep(0.1)
        return True

    def to_task():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Akidu Valley":
            tl_api.teleport("Akidu Valley")
            return
        if not move(-52145.046875, 499993.4375, -35366.71484375): return
        tl_api.active_npc("Orc Building")
        time.sleep(0.1)
        tl_api.clear_chat(5)
        tl_api.clear_animation("f")

    # if n == 1:
    UI_list = [
        "Speak with Zarek",  # 0
    ]
    print(search_UI_list(UI_list))
    if search_UI_list(UI_list) is None:
        to_task()

    if search_UI_list(UI_list) == 0:
        if not move(-64559.8515625, 487876.46875, -51147.1171875): return
        time.sleep(0.2)
        tl_api.active_npc("Zarek")
        time.sleep(0.2)
        tl_api.clear_animation("f")
