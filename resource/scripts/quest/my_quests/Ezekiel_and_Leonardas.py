import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    def go_to_Hall():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Hall of Oaths":
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Temple of Sylaveth":
                tl_api.teleport("Temple of Sylaveth")
                return
            position = {'x': -247542, 'y': 699753, 'z': -36669}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                         tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                         position['z']) > 200:
                if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            time.sleep(0.2)
            tl_api.active_npc("Ezekiel's Seal")
            time.sleep(0.2)
            tl_api.clear_animation("f")
            return

    if n == 1:
        def call():
            li2 = tl_api.get_sorted_list("Ezekiel's Headgear")
            if li2 and tl_api.target_distance(li2[0]) < 2:
                return True
            return False
        
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Hall of Oaths":
            go_to_Hall()
            return

        if not tl_api.path_move_position(-197232, 700842, -52337): return
        li1 = tl_api.get_sorted_list("Ezekiel's Headgear")
        if li1:
            tl_api.path_move_position(li1[0].m_x, li1[0].m_y, li1[0].m_z, call)
            time.sleep(2)
            tl_api.active_npc("Ezekiel's Headgear", z=200)
            time.sleep(2)
            tl_api.clear_chat(2)
            tl_api.click_keyboard("w")

    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Hall of Oaths":
            go_to_Hall()
            return
        position = {'x': -197376, 'y': 701465, 'z': -52337}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                     position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
        time.sleep(0.2)
        tl_api.active_npc("Infinity Wheel")
        time.sleep(0.2)
        tl_api.clear_animation("f")

    if n == 3:
        tl_api.exit_dungeon()
        # tl_api.teleport("Vienta Village")
