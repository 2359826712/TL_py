# -*- coding: utf-8 -*-
from tlapi import TLApi
import time


def execute_tasks(quest_number, tl_api: TLApi):
    

    def to_hall():
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Canina Village", "Grayclaw Forest", "Wolf King Hill"):
                    tl_api.teleport("Grayclaw Forest")
                    return
                target = tl_api.get_sorted_list("Lycans' Hall")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2 and not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    tl_api.path_move_position(-172812.703125, 477038.8125, -38200.92578125, None)
                tl_api.active_npc("Lycans' Hall")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("esc")
            pass
    
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")

    if quest_number == 1:
        def match_moon():
            tl_api.click_keyboard("w")
            if tl_api.path_move_position(-174095.46875, 473862.3125, -38719.56640625) == False: return
            time.sleep(1)
            tl_api.active_npc("Incantation Pillar")
            time.sleep(8)
            if tl_api.path_move_position(-173716.15625, 474612.09375, -38721.20703125) == False: return
            time.sleep(1)
            tl_api.active_npc("Incantation Pillar")
            time.sleep(5.5)
            if tl_api.check_player_effect("Effect_EventScript_Stun"):
                if tl_api.path_move_position(-172908.359375, 476768.65625, -38200.46875) == False: return
                tl_api.active_npc("Lycans' Hall")
                time.sleep(1)
                return

        UI_list = [
            "Speak with Clay",  # 0
            "Investigate the Full Moonstone",  # 1
            "Remove the hall's spell with Clay",  # 2
        ]
        ui_list = tl_api.serach_ui(UI_list)
        print(ui_list)
        # print(search_UI_list(UI_list))
        # if not search_UI_list(UI_list):
        if not tl_api.in_dungeon():
            # if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Lycans' Hall":
            to_hall()
        if ui_list == 0:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Clay")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-173485.234375, 474278.5, -38714.25, None) == False: return
                tl_api.active_npc("Clay")
                tl_api.clear_chat(2)
                time.sleep(1.5)
            tl_api.clear_animation("f")
        if ui_list == 1:
            target = tl_api.get_sorted_list("Full Moonstone")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                if tl_api.path_move_position(-173485.234375, 474278.5, -38714.25, None) == False: return
            tl_api.active_npc("Full Moonstone",z=200)
            tl_api.clear_chat(4)
            time.sleep(1)
        if ui_list == 2:
            target = tl_api.get_sorted_list("Full Moonstone")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                if tl_api.path_move_position(-173485.234375, 474278.5, -38714.25, None) == False: return
            tl_api.active_npc("Full Moonstone",z=200)
            time.sleep(1)
            if tl_api.find_text("Use", 1):
                tl_api.clear_chat(4)
                time.sleep(8)
            match_moon()
        pass
    if quest_number == 2:
        
        if tl_api.af_api.api_GetLocalPlayer():
            UI_list = [
                "Speak with Clay"
            ]
            list_ui=tl_api.serach_ui(UI_list)
            print(list_ui)
            if not tl_api.in_dungeon():
            # if tl_api.find_text("Go to Jacque Hander's Office in Stonegard Castle to continue the adventure") or tl_api.find_text("Go to Lycans' Hall to continue the adventure"):
                to_hall()
            if list_ui == 0:
                if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    target = tl_api.get_sorted_list("Clay")
                    if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                        if tl_api.path_move_position(-173485.234375, 474278.5, -38714.25, None) == False: return
                    tl_api.active_npc("Clay")
                    tl_api.clear_chat(2)
                    time.sleep(1.5)
            tl_api.clear_animation("f")
    if quest_number == 3:
        def is_buff(K):
            if tl_api.check_player_effect(K):
                return True
            return False

        point = [
            ["Effect_CCG_LycanPuzzle_Deliver_F_DND", -175057.015625, 474848.84375, -38614.06640625],  # 黄半
            ["Effect_CCG_LycanPuzzle_Deliver_E_DND", -172760.1875, 475046.75, -38311.15234375],  # 黄牙
            ["Effect_CCG_LycanPuzzle_Deliver_C_DND", -174096.234375, 475504.5625, -38318.8984375],  # 蓝牙
            ["Effect_CCG_LycanPuzzle_Deliver_B_DND", -172062.65625, 473697.09375, -38598.27734375],  # 蓝半
            ["Effect_CCG_LycanPuzzle_Deliver_G_DND", -173352.84375, 472687.90625, -38529.45703125],  # 黄残AS
            ["Effect_CCG_LycanPuzzle_Deliver_A_DND", -174843.53125, 473098.90625, -38496.4296875],  # 蓝残
        ]
        if tl_api.af_api.api_GetLocalPlayer():
            UI_list = [
                "Use the Power of Morph to remove the"
            ]
            list_ui=tl_api.serach_ui(UI_list)
            print(list_ui)
            if not tl_api.in_dungeon():
            # if tl_api.find_text("Go to Jacque Hander's Office in Stonegard Castle to continue the adventure") or tl_api.find_text("Go to Lycans' Hall to continue the adventure"):
                to_hall()
            if list_ui==0:
                target = tl_api.get_sorted_list("Full Moonstone")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-173573.984375, 473964.96875, -38714.625, None) == False: return
                tl_api.active_npc("Full Moonstone")
                tl_api.clear_chat(4)
                time.sleep(1)
                while True:
                    A = 0
                    for k in point:
                        if is_buff(k[0]):
                            A = 1
                            tl_api.click_keyboard("w")
                            if tl_api.path_move_position(k[1], k[2], k[3]) == False: return
                            tl_api.active_npc("Incantation Pillar")
                            time.sleep(1.5)
                    if tl_api.check_player_effect("Effect_CCG_LycanPuzzle_Deliver_D_DND"):
                        break
                    if A == 0:
                        break
                target = tl_api.get_sorted_list("Full Moonstone")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-173573.984375, 473964.96875, -38714.625, None) == False: return
                tl_api.active_npc("Full Moonstone")
                tl_api.clear_chat(4)
                time.sleep(1)
                return
    if quest_number == 4:
        if not tl_api.in_dungeon():
        # if tl_api.find_text("Go to Jacque Hander's Office in Stonegard Castle to continue the adventure") or tl_api.find_text("Go to Lycans' Hall to continue the adventure"):
            to_hall()
        if tl_api.af_api.api_GetLocalPlayer():
            UI_list = [
                "Investigate the energy surrounding the",
                "Speak with Clay"
            ]
            list_ui=tl_api.serach_ui(UI_list)
            print(list_ui)
            if list_ui == 0:
                if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    target = tl_api.get_sorted_list("Mysterious Energy")
                    if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                        if tl_api.path_move_position(-174581.5625, 470564.1875, -38531.88671875, None) == False: return
                    tl_api.active_npc("Mysterious Energy")
                    time.sleep(1)
                tl_api.clear_animation("f")
            if list_ui == 1:
                if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    target = tl_api.get_sorted_list("Clay")
                    if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                        if tl_api.path_move_position(-174408.546875, 470596.4375, -38522.51171875, None)  == False: return
                    tl_api.active_npc("Clay")
                    time.sleep(1)
            tl_api.clear_animation("f")
    if quest_number == 5:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Canina Village":
                tl_api.teleport("B")
                return
