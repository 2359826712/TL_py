# -*- coding: utf-8 -*-
def execute_tasks(quest_number, tl_api):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Nesting Grounds":
                tl_api.teleport("Nesting Grounds")
                return
            if tl_api.point_distance(-326315.125, 590022.1875, -46660.50390625) > 200:
                tl_api.path_move_position(-326315.125, 590022.1875, -46660.50390625)
                return
            if tl_api.find_text("Check again thoroughly"):
                tl_api.clear_chat(3)
                return
            tl_api.active_npc("Wrecked Carriage")
        pass
    elif quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Nesting Grounds":
                tl_api.teleport("Nesting Grounds")
                return
            if tl_api.point_distance(-319818.84375, 583429.375, -45850.94921875) > 200:
                tl_api.path_move_position(-319818.84375, 583429.375, -45850.94921875)
                return
            if tl_api.find_text("Check again thoroughly"):
                tl_api.clear_chat(3)
                return
            tl_api.active_npc("Abandoned Carriage")
        pass
    elif quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Nesting Grounds":
                tl_api.teleport("Nesting Grounds")
                return
            if tl_api.point_distance(-318722.5625, 572383.125, -45652.81640625) > 200:
                tl_api.path_move_position(-318722.5625, 572383.125, -45652.81640625)
                return
            if tl_api.find_text("Check the scroll"):
                tl_api.clear_chat(3)
                return
            tl_api.active_npc("Broken Carriage")
        pass