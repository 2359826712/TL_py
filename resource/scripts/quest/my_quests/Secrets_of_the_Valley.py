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
        if not move(-52145.046875,499993.4375,-35366.71484375): return
        tl_api.active_npc("Orc Building")
        time.sleep(0.1)
        tl_api.clear_chat(5)
        tl_api.clear_animation("f")

    # if n == 1:
    UI_list = [
        "Defeat the Orc Shadowmancer",  # 0
    ]
    index_ui = tl_api.serach_ui(UI_list)
    print(index_ui)
    if index_ui == None:
        to_task()

    if index_ui == 0:
        print(1)
        p_list = [
            [-70608.546875, 482529.5, -49357.20703125],
            [-70659.1640625, 483642.65625, -49485.796875],
            [-69558.2265625, 484482.59375, -49745.3359375],
            [-68304.7890625, 483572.90625, -49778.453125],
        ]
        for i,k in enumerate(p_list):
            if not move(*k): return
            if i == 0:

                mos = tl_api.get_sorted_list(["Orc Fighter","Orc Executioner", "Small Wooden Barricade"])
                if mos:
                    for k, value in enumerate(mos):
                        if value.m_utf8name == "Small Wooden Barricade" :
                            if tl_api.target_distance(value)<10:
                                tl_api.af_api.api_FacingCoordinates(value.m_x, value.m_y,
                                                                  tl_api.af_api.api_GetLocalPlayer().m_z + 50)
                                tl_api.af_api.api_SelectObject(value.m_id)
                                tl_api.click_keyboard("e")
                        else:
                            tl_api.attack_target(value)
        # tl_api.list_move(p_list, 1)
        # mos = tl_api.get_sorted_list(30)
        # if mos:
        #     for k in range(0, len(mos)):
        #         # if not mos[k].m_utf8name == "Small Wooden Barricade":
        #         tl_api.attack_target(mos[k])
        # time.sleep(0.2)
        # move({'x': -67261.890625, 'y': 485966, 'z': -50715.515625})
        # time.sleep(5)
        print(2)
        if not move(-65699.703125,486984.5625,-51098.03125): return
        print(3)
        if tl_api.move_position(-65948.6328125, 487320.21875, -50912.52734375) == False: return
        mos = tl_api.get_sorted_list("Orc Shadowmancer")
        if mos:
            for k, value in enumerate(mos):
                tl_api.attack_target(value)
        mos1 = tl_api.get_sorted_list("Cruel Orc Butcher")
        if mos1:
            for k, value in enumerate(mos1):
                tl_api.attack_target(value)
        time.sleep(0.2)
