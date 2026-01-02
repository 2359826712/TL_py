# -*- coding: utf-8 -*-
from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):
    def is_Disconnected():
        if not tl_api.in_dungeon():
        # if tl_api.find_text("Go to Jacque Hander's Office in Stonegard Castle to continue the adventure") or tl_api.find_text("Go to the Library in Purelight Tower 1F to continue the adventure"):
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
                    tl_api.teleport("Purelight Tower")
                    return "刷新"
                if tl_api.point_distance(-357830.8125, 457842.1875, -41440.484375) > 200:
                    tl_api.path_move_position(-357830.8125, 457842.1875, -41440.484375)
                    return "刷新"
                tl_api.active_npc("Purelight Tower Library")
                tl_api.clear_chat(1)
                time.sleep(1)
                return "刷新"
            tl_api.clear_animation("esc")
            return "刷新"
        return True
        
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")

    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
                    tl_api.teleport("Purelight Tower")
                    return
                if tl_api.point_distance(-357830.8125, 457842.1875, -41440.484375) > 200:
                    tl_api.path_move_position(-357830.8125, 457842.1875, -41440.484375)
                    return
                tl_api.path_move_position(-357830.8125, 457842.1875, -41440.484375)
                tl_api.active_npc("Purelight Tower Library")
                tl_api.clear_chat(1)
                time.sleep(1)
            tl_api.clear_animation("esc")

        pass
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if is_Disconnected() == "刷新": return
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Clay")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-358738.78125, 457323.6875, -41440.48046875)
                tl_api.active_npc("Clay")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
        pass
    if quest_number == 3:
        point = [
            (-358396.25, 457201.75, -41440.4375, "Someone's Book"),
            (-358671.46875, 457794.34375, -41439.74609375, "Old Book"),
            (-358147.5625, 458291, -41439.74609375, "Organized Book"),
            (-358208.1875, 457295.65625, -41440.484375, "Book in the Corner")
        ]
        if tl_api.af_api.api_GetLocalPlayer():
            UI_list = [
                "Find a book about Sylaveth"
            ]
            list_ui = tl_api.serach_ui(UI_list)
            print(list_ui)
            if is_Disconnected() == "刷新": return
            if list_ui == 0:
                for k in point:
                    target = tl_api.get_sorted_list(k[3])
                    if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                        tl_api.path_move_position(k[0], k[1], k[2])
                    tl_api.active_npc(k[3])
                    tl_api.clear_chat(2)
                    time.sleep(1)
                    tl_api.clear_animation("f")
        pass
    if quest_number == 4:
        if tl_api.af_api.api_GetLocalPlayer():
            if is_Disconnected() == "刷新": return
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Clay")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-358412.0625, 457223.25, -41440.484375)
                tl_api.active_npc("Clay")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
        pass
        time.sleep(5)
    if quest_number == 5:
        if not tl_api.in_dungeon():
        # if tl_api.find_text("Go to the Library in Purelight Tower 1F to continue the adventure"):
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
                    tl_api.teleport("Purelight Tower")
                tl_api.path_move_position(-357830.8125, 457842.1875, -41440.484375)
                tl_api.active_npc("Purelight Tower Library")
                tl_api.clear_chat(1)
            tl_api.clear_animation("esc")
            time.sleep(5)