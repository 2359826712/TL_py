from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):
    def is_Disconnected():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Clay's Office":
            if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
                tl_api.teleport("Purelight Tower")
                return False
            if tl_api.point_distance(-357451.875, 457265.3125, -39848.859375,n=1) > 200:
                tl_api.path_move_position(-357451.875, 457265.3125, -39848.859375, None)
                return False
            tl_api.active_npc("Clay's Office")
            tl_api.clear_chat(2)
            time.sleep(1)
            tl_api.clear_animation("f")
            time.sleep(2)
            return False
        return True
    
    


    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
                tl_api.teleport("Purelight Tower")
                time.sleep(1)
                return
            if tl_api.point_distance(-357451.875, 457265.3125, -39848.859375,n=1) > 200:
                tl_api.path_move_position(-357451.875, 457265.3125, -39848.859375, None)
            tl_api.active_npc("Clay's Office")
            tl_api.clear_chat(2)
            time.sleep(1)
            tl_api.clear_animation("f")
            time.sleep(2)
        pass
    if quest_number == 2:
        if not is_Disconnected():
            return
        time.sleep(1)
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Henson")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-358093.125, 457719.84375, -39847.28515625, None)
                tl_api.active_npc("Henson")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
        pass
    if quest_number == 3:
        if not is_Disconnected():
            return
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                time.sleep(2)
                target = tl_api.get_sorted_list("Clay")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-358093.125, 457719.84375, -39847.28515625, None)
                tl_api.active_npc("Clay")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
        pass
    if quest_number == 4:
        if not is_Disconnected():
            return
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                time.sleep(2)
                target = tl_api.get_sorted_list("Harden")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-358468.71875, 457043.25, -39847.03125, None)
                tl_api.active_npc("Harden")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
        pass