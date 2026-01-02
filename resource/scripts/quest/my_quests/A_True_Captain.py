# -*- coding: utf-8 -*-
import time
import os
from tlapi import TLApi
def execute_tasks(quest_number, tl_api:TLApi):
    def is_dungeon():
        if tl_api.af_api.api_GetLocalPlayer():
            # ui=[
            #     "Use ^<keyicon=B>Return to travel to Starlight Observatory Ruins, and then inform the Laslan Guard by the entrance about the attack.",
            #     "Speak with Stephen at the Starlight Observatory Ruins entrance to continue the adventure"
            # ]
            # for k in ui:
            if not tl_api.in_dungeon():
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Starlight Observatory Ruins","Urstella Fields"):
                    tl_api.teleport("Starlight Observatory Ruins")
                    return "刷新"
                if tl_api.point_distance(-349208.15625, 554469.125, -45084.71484375,n=3) > 200:
                    print("移动")
                    if not tl_api.path_move_position(-349208.15625, 554469.125, -45084.71484375, tl_api.in_dungeon):
                        return "刷新"
                if tl_api.find_text("You must hear about the attack!"):
                    tl_api.clear_chat(4)
                tl_api.active_npc("Stephen")
                return "刷新"
    
    if quest_number == 1:
        # tl_api.set_window_size()
        pictures = [
            "A wooden stake upon which hang the spoils of the Goblin",
            "The lower jaw is open.",
            "You take out the armband."
        ]
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.find_text("Examine") and not tl_api.find_text("Control"):
                if is_dungeon() == "刷新":return
                target = tl_api.get_sorted_list("Gnoller's Staff")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-350044.625, 555541.3125, -45308.81640625, None)
                    time.sleep(0.5)
                tl_api.active_npc("Gnoller's Staff",z=200)
                time.sleep(1)
                tl_api.clear_chat(2)
                return
                
        time.sleep(2)

        if tl_api.find_text("Examine") and tl_api.find_text("Control"):
            for i, pic in enumerate(pictures):
                x = 0
                y = 0
                if i == 0:
                    x = 940
                    y = 520
                elif i == 1:
                    x = 860
                    y = 520
                elif i == 2:
                    x = 800
                    y = 370
                    time.sleep(2)
                if tl_api.find_text(f"{pic}"):
                    tl_api.mouse_down_up(x, y, click_sleep=1.5)
            pass
    elif quest_number == 2:
        if is_dungeon() == "刷新":return
        if tl_api.find_text("Investigate") :
            tl_api.clear_animation("esc")
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if len(tl_api.get_sorted_list("Henson")) <= 0:
                    tl_api.teleport("Starlight Observatory Ruins")
                    return
                target = tl_api.get_sorted_list("Henson")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-349447.75, 555150.0625, -45248.66796875, None)
                    time.sleep(0.5)
                tl_api.active_npc("Henson",active=True,z=100)
                time.sleep(1)
            if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                tl_api.clear_animation("f")
            
    elif quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Starlight Observatory Ruins", "Urstella Fields", "Carmine Forest"):
                    tl_api.teleport("Starlight Observatory Ruins")
                    return
                target = tl_api.get_sorted_list("Ruffello")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-352509.8125, 535976.9375, -47374.42578125, None)
                    time.sleep(0.5)
                # if tl_api.find_text("That could've turned out worse") and tl_api.find_text("Are you alright?"):
                    
                tl_api.active_npc("Ruffello",active=True,z=100)
                time.sleep(1)
                tl_api.clear_chat(4)
                return
            tl_api.clear_animation("f")
            pass
    pass