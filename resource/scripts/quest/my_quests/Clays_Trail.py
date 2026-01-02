# -*- coding: utf-8 -*-
import time

from tlapi import TLApi
def execute_tasks(quest_number, tl_api: TLApi):
    def is_Disconnected():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Clay's Office":
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
                    tl_api.teleport("Purelight Tower")
                    return False
                # target = tl_api.get_sorted_list("Clay's Office")
                if tl_api.point_distance(-357429.375, 457251.1875, -39848.859375,n=1) > 200:
                # if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-357429.375, 457251.1875, -39848.859375, None) == False: return
                    return False
                tl_api.active_npc("Clay's Office")
                tl_api.clear_chat(3)
                time.sleep(1)
                return False
            tl_api.clear_animation("f")
            return False
        return True
    
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
    
    if quest_number == 1:
        if not is_Disconnected():return
        UI_list = [
            "Put down Clay's Bag",
            "Investigate Clay's Bag"
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if index_ui == 0:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Empty Spot above the Desk")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-358827.65625, 457342, -39839.6328125, None) == False: return
                tl_api.active_npc("Empty Spot above the Desk")
                tl_api.clear_chat(3)
                time.sleep(1)
            tl_api.clear_animation("f")
        if index_ui == 1:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Clay's Bag")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-358827.65625, 457342, -39839.6328125, None) == False: return
                tl_api.active_npc("Clay's Bag")
                tl_api.clear_chat(3)
                time.sleep(1)
            tl_api.clear_animation("f")
    if quest_number == 2:
        if not is_Disconnected():return
        UI_list = [
            "Put down Destroyed Lunar-0",
            "Investigate Destroyed Lunar-0"
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if index_ui == 0:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Empty Spot above the Desk")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-358276.78125, 457781.53125, -39847.28515625, None) == False: return
                tl_api.active_npc("Empty Spot above the Desk")
                tl_api.clear_chat(3)
                time.sleep(1)
            tl_api.clear_animation("f")
        if index_ui == 1:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Lunar-0")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-358276.78125, 457781.53125, -39847.28515625, None) == False: return
                tl_api.active_npc("Lunar-0")
                tl_api.clear_chat(3)
                time.sleep(1)
            tl_api.clear_animation("f")
    if quest_number == 3:
        if not is_Disconnected():return
        UI_list = [
           "using the Infinity Wheel"
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if index_ui == 0:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Infinity Wheel")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-357955.5, 457822.84375, -39847.28515625, None) == False: return
                tl_api.active_npc("Infinity Wheel")
                tl_api.clear_chat(1)
                time.sleep(1)
            tl_api.clear_animation("f")
    if quest_number == 4:
        if tl_api.in_dungeon():
        # if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
            tl_api.teleport("B")
            time.sleep(1)
