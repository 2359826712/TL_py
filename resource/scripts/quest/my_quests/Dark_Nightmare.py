# -*- coding: utf-8 -*-
from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):

    def is_Disconnected():
        if not tl_api.in_dungeon():
        # if tl_api.find_text("Enter the Black Energy in the Ruins of Turayne to continue the adventure"):
            if tl_api.af_api.api_GetLocalPlayer():
                if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    if len(tl_api.get_sorted_list("Massive Black Energy")) <= 0:
                        tl_api.teleport("Shadowed Crypt")
                        return "刷新"
                    target = tl_api.get_sorted_list("Massive Black Energy")
                    if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                        if tl_api.path_move_position(-389985.59375, 409392.625, -52983.890625, None) == False: return
                        return "刷新"
                    tl_api.active_npc("Massive Black Energy")
                    tl_api.clear_chat(2)
                    time.sleep(1)
                    return "刷新"
                tl_api.clear_animation("esc")
                return None
    
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")

    
    tl_api.clear_tips_ui()
    
    if quest_number == 1:
        UI_list = [
            "Investigate the Tracks of the Resistance",
            "Light up the darkness and go deeper",
        ]
        list_ui = tl_api.serach_ui(UI_list)
        print(list_ui)
        point = [
            (-857535.875, 633051.8125, -51115.7734375), # 4s
            (-856635.625, 634906.0625, -50983.375), #   Wraith
            (-858834.5625, 634358.8125, -51027.2734375), #Kamur,Berserk Wolf
            (-859527.3125, 635415.625, -50990.06640625),
            (-860807.25, 635380.5, -51045.51953125),
            (-861795.5, 636112.625, -51054.1015625),
            (-863183.25, 636480.5625, -50943.1171875), #  Ghoul
        ]
        if is_Disconnected() == "刷新":return
        if list_ui == 0:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Resistance Soldier's Track")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-856635.5625, 632292, -51135.28125) == False: return
                tl_api.active_npc("Resistance Soldier's Track")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
        if list_ui == 1:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                a = tl_api.format_point(point)
                index = tl_api.get_nearest_point(a)
                for k in range(index, len(a)):
                    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "???":
                        return
                    if tl_api.path_move_position(a[k].x, a[k].y, a[k].z) == False: return
                    time.sleep(5)
                    if k == 1:
                        objects = tl_api.get_sorted_list("Wraith")
                        if objects:
                            for obj in objects:
                                tl_api.attack_target(obj)
                    if k == 2:
                        npcs = ["Kamur", "Berserk Wolf"]
                        for npc in npcs:
                            objects = tl_api.get_sorted_list(npc)
                            if objects: 
                                for obj in objects:
                                    tl_api.attack_target(obj)
                    if k == 6:
                        objects = tl_api.get_sorted_list("Ghoul")
                        if objects:
                            for obj in objects:
                                tl_api.attack_target(obj)
                pass
        time.sleep(2)
        tl_api.clear_animation("esc")
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if len(tl_api.get_sorted_list("Clay")) <= 0:
                    tl_api.teleport("Shadowed Crypt")
                    return
                target = tl_api.get_sorted_list("Clay")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    #-389737.1875, 408976.40625, -52962.75 老
                    if tl_api.path_move_position(-389837.25, 408938.125, -52969.04296875, None) == False: return
                tl_api.active_npc("Clay", active=True, z=200)
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
