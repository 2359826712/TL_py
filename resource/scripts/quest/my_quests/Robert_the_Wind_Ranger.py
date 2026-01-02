# -*- coding: utf-8 -*-
import time
def execute_tasks(quest_number, tl_api):
    if quest_number == 1:
        def active_waypoint():
            tl_api.path_move_position(-312945.71875, 606560.3125, -42913.3515625)
            tl_api.active_npc('Waypoint')
            time.sleep(1.5)
            tl_api.clear_animation("esc")
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.is_waypoint_open("Nesting Grounds") == False:
                # 如果在哪些地图，可以不用传送，直接跑
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Urstella Fields", "Starlight Observatory Ruins", "Carmine Forest", "Nesting Grounds"):
                    active_waypoint()
                    return
                tl_api.teleport("Carmine Forest")  # 传送最近的传送点
                time.sleep(1)
                return
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Nesting Grounds":
                tl_api.teleport("Nesting Grounds")
                return 
            target = tl_api.get_sorted_list("Robert")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 3:
                tl_api.path_move_position(-313380, 606225, -42919, None)
                time.sleep(0.5)
            tl_api.active_npc("Robert")
            tl_api.clear_chat(2)
            time.sleep(0.5)
            tl_api.clear_animation("f")
            tl_api.click_keyboard("w")
        pass