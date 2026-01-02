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
        if not move(-52208.8515625, 500169.65625, -35366.5703125): return
        tl_api.active_npc("Orc Building")
        time.sleep(0.1)
        tl_api.clear_chat(5)
        tl_api.clear_animation("f")

    # if n == 1:
    UI_list = [
        "Inspect the Prison Door",  # 0
        "Avoid the Akidu orcs and find Benny",  # 1
        "Speak with imprisoned Benny",  # 2
        "Speak with Benny, who has become a",  # 3
        # "Locate and eat Stinky Mugwort",  # 4
        "Find and eat Stinky Mugwort",  # 4
        "Speak with Benny, who has reverted to",  # 5
    ]
    index_ui = tl_api.serach_ui(UI_list)
    print(index_ui)
    if index_ui == None:
        to_task()

    if index_ui == 0:
        if not move(-71239.8671875, 467237.375,-47151.47265625): return
        time.sleep(0.2)
        tl_api.active_npc("Orc Prison Door")
        time.sleep(0.2)
        tl_api.clear_chat(3)
        time.sleep(2)
        if not move(-72070.2578125, 467658.53125, -47069.8515625): return
        time.sleep(5)
    if index_ui == 1:
        p_list = [
            [-72070.2578125, 467658.53125, -47069.8515625],
            [-74800.2734375, 467493.6875, -46199.60546875],
            [-75343.46875, 468073.1875, -46173.9296875],
            [-73332.8984375, 479009, -47556.05859375],
        ]
        p_list = tl_api.format_point(p_list)
        for k in range(0, len(p_list)):
            if tl_api.path_move_position(p_list[k].x, p_list[k].y, p_list[k].z) == False: return
            time.sleep(1)
            if k == 0:
                time.sleep(5)
    if index_ui == 2:
        if not move(-73332.8984375,479009,-47556.05859375): return
        time.sleep(0.2)
        tl_api.active_npc("Orc Prison Door",active=True,z=200)
        time.sleep(0.2)
        tl_api.clear_chat(4)
        time.sleep(8)
        tl_api.clear_animation("f")
    if index_ui == 3:
        if not move(-73332.8984375,479009,-47556.05859375): return
        time.sleep(0.2)
        tl_api.active_npc("Benny",active=True,z=200)
        time.sleep(0.2)
        tl_api.clear_animation("f")

    if index_ui == 4:
        if not move(-71794.5859375,482137.6875,-49082.33984375): return
        time.sleep(0.2)
        tl_api.active_npc("Stinky Mugwort",active=True,z=200)
        time.sleep(0.2)
        tl_api.clear_animation("f")
        time.sleep(0.3)

    if index_ui == 5:
        # monster_list = tl_api.get_sorted_list(10)
        # if monster_list:
        #     tl_api.attack_target(monster_list[0])
        if not move(-71794.5859375, 482137.6875,-49082.33984375): return
        time.sleep(0.2)
        tl_api.active_npc("Benny",active=True,z=200)
        time.sleep(0.2)
        tl_api.clear_animation("f")