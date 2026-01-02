import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    if tl_api.find_text("Use Teleport Magic Circle"):
        if not tl_api.path_move_position(-274779.09375, 630330.3125, -47241.60546875): return
        time.sleep(0.1)
        tl_api.active_npc("Simple Teleport Circle")
        tl_api.clear_animation("f")

    def to_wine_cellar():
        print(1)
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Wine Storehouse":
            print(2)
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
                tl_api.teleport("Vienta Village")
                return
            position = {'x': -276698.40625, 'y': 630129.9375, 'z': -47218.58984375}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                         tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                         position['z']) > 200:
                if not tl_api.path_move_position(position['x'], position['y'], position['z']): return
                return
            tl_api.active_npc("Wine Storehouse")  # Wine Cellar
            time.sleep(0.5)
            tl_api.clear_chat(2)
            time.sleep(0.5)
            tl_api.clear_animation("f")
            return

    if n == 1:
        if tl_api.in_dungeon():
            tl_api.teleport("B")
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
            tl_api.teleport("Vienta Village")
            time.sleep(2)
            return
        position = {'x': -276416.9375, 'y': 630154.9375, 'z': -47224.5}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                     position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        tl_api.active_npc("Wine Cellar")
        time.sleep(0.5)
        tl_api.clear_chat(2)
        time.sleep(0.5)
        tl_api.clear_animation("f")

    if n == 2:
        ui_list2 = [
            "Take care of Sophia",
            "Defeat the Ghouls nearby",
        ]
        index = tl_api.serach_ui(ui_list2)
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Wine Storehouse":
            to_wine_cellar()
            return

        if index == 0:
            position = {'x': -274170.9375, 'y': 630272.8125, 'z': -47141.60546875}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                         tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                         position['z']) > 200:
                if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
                return
        if index == 1:
            mos = tl_api.get_sorted_list("Ghoul")
            if mos:
                for k in mos:
                    tl_api.attack_target(k)

    if n == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Wine Storehouse":
            to_wine_cellar()
            return
        if tl_api.find_text("Take care of Sophia, who has collapsed"):
            position = {'x': -274336.1875, 'y': 630281.375, 'z': -47241.60546875}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                         tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                         position['z']) > 200:
                if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
                return
            tl_api.active_npc("Sophia", z=200)
            time.sleep(0.5)
            tl_api.clear_chat(2)
            time.sleep(0.5)
            tl_api.clear_animation("f")

    if n == 4:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Wine Storehouse":
            to_wine_cellar()
            return

        position = {'x': -274299.0, 'y': 630315.0, 'z': -47242.0}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                     position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        tl_api.active_npc("Someone's Glasses", z=200)
        time.sleep(0.1)
        tl_api.clear_animation("f")

    if n == 5:
        ui_list5 = [
            "Speak with Rutaine",
            "Use Teleport Magic Circle"
        ]
        index = tl_api.serach_ui(ui_list5)
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Wine Storehouse":
            to_wine_cellar()
            return
        if index == 0:
            position = {'x': -274484.0, 'y': 630344.0, 'z': -47242.0}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                         tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                         position['z']) > 200:
                if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
                return
            tl_api.active_npc("Rutaine")
            time.sleep(0.5)
            tl_api.clear_chat(2)
            time.sleep(0.5)
            tl_api.clear_animation("f")
            time.sleep(5)
            if index == 1:
                if not tl_api.path_move_position(-274779.09375, 630330.3125, -47241.60546875): return
                time.sleep(0.1)
                tl_api.active_npc("Simple Teleport Circle")
                tl_api.wait_for_active()
                tl_api.clear_animation("f")
