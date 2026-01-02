import time

from tlapi.tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: 
        tl_api.clear_animation("f")
        return
    
    def to_Clinic():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village Clinic" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
            tl_api.teleport("Vienta Village")
        position = {'x': -264298, 'y': 618737, 'z': -42986}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                     position['z']) > 200:
            if not tl_api.path_move_position(position['x'], position['y'], position['z']): return

        time.sleep(0.2)
        tl_api.active_npc("Vienta Village Clinic")
        time.sleep(2)
        tl_api.click_keyboard("f")

    # fs: widget:1f06bf12510  rect:1122 , 229 , 333 , 41  text:Move to Traveler Plaza and Relay Your Findings
    if n == 1:
        # if tl_api.find_text("Go to Traveler Plaza and tell them about the Blood Ritual"):
        if not tl_api.in_dungeon():
            to_Clinic()
            return
        if tl_api.find_text("Move to Traveler Plaza and Relay Your Findings") or tl_api.find_text("Inform Alban about the Blood"):
            position = {'x': -262041, 'y': 609929, 'z': -43388}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
                if not tl_api.path_move_position(position['x'], position['y'], position['z']): return

            li = tl_api.get_sorted_list("Alban")
            if li:
                if not tl_api.path_move_position(li[0].m_x, li[0].m_y, li[0].m_z): return
                time.sleep(0.2)
                tl_api.active_npc("Alban")
                time.sleep(0.5)
                tl_api.click_keyboard("f")
                tl_api.clear_animation("f")
                # tl_api.teleport("Vienta Village")
