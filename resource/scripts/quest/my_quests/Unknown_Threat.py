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

    def open_TP():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Watcher's Post":
            tl_api.teleport("Watcher's Post")
            return False
        return True

    def search_UI_list(lists):
        for k in range(len(lists)):
            if tl_api.find_text(lists[k]):
                return k

    def in_position():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in (
                "Watcher's Post", "Fonos Basin"):
            if tl_api.in_dungeon():
                tl_api.teleport("B")
                return False
            tl_api.teleport("Watcher's Post")
            return False
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Fonos Basin":
            if not move(-433560.09375,417264.5625,-42919.453): return
            tl_api.active_npc("Zarek")
            tl_api.clear_animation("f")
            return False
        return True

    if n == 1:
        in_position()
        # if not tl_api.in_dungeon():
        #     tl_api.teleport("B")
        #     return
        # if not open_TP():return
        # if not move(-433560.09375,417264.5625,-42919.4531): return
        # tl_api.active_npc("Zarek")
        # tl_api.clear_animation("f")

    if n == 2:
        if not in_position():return
        if not move(-427074.125,413804.21875,-43116.52343): return
        tl_api.active_npc("Zarek")
        tl_api.clear_animation("f")

    if n == 3:
        if not in_position():return

        def call(name):
            li2 = tl_api.get_sorted_list(name)
            if li2:
                if tl_api.target_distance(li2[0]) < 5:
                    print(1)
                    return True

        UI_list = [
            "Speak with Zarek",  # 0
            "Speak with Agitated Orc Soldier",  # 1
            "Speak with Enraged Orc",  # 2
            "Speak with Sensitive Orc Archer",  # 3
        ]
        index_ui=tl_api.serach_ui(UI_list)
        print(index_ui)

        if index_ui == 0:
            if not move(-427018.0625,413804.84375,-43116.4335937): return
            time.sleep(0.2)
            tl_api.active_npc("Zarek")
            time.sleep(0.2)
            tl_api.clear_chat(3)
            time.sleep(5)
            return
        elif index_ui == 1:
            if not move(-424641.71875,411876.5,-43068.847656): return
            time.sleep(0.2)
            tl_api.active_npc("Agitated Orc Soldier")
            time.sleep(0.2)
            tl_api.clear_chat(3)
            time.sleep(5)
            return
        elif index_ui == 2:
            if not move(-422279.5625,412095.59375,-42900.51953): return
            time.sleep(0.2)
            tl_api.active_npc("Enraged Orc Brawler")
            time.sleep(0.2)
            tl_api.clear_chat(3)
            time.sleep(5)
            return
        elif index_ui == 3:
            p_list = [
                [-421266.5625, 412326.3125, -42877.96484375],
                [-418858.78125, 411040.375, -42785.7109375],
                [-417280.34375, 408636.59375, -42452.828125]
            ]
            tl_api.list_move(p_list, 1)
            if not move(-417040.78125,408722.125,-42446.6601562): return
            time.sleep(0.2)
            tl_api.active_npc("Observant Orc Archer")# Sensitive Orc Archer
            time.sleep(0.2)
            tl_api.clear_chat(3)
            time.sleep(5)

