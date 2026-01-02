# -*- coding: utf-8 -*-

from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):

    def reply():
        if tl_api.af_api.global_QuickSlot:
            if tl_api.get_player_health() < 0.7:
                for k, value in enumerate(tl_api.af_api.global_QuickSlot):
                    if value.m_Name in ("Nature's Blessing", "DaVinci's Courage", "Healing Touch") and value.m_Cooling == False and value.m_Resources < tl_api.af_api.api_GetLocalPlayer().m_mp:
                        print(f"使用技能 {k + 1} :  {value.m_Name}")
                        tl_api.click_keyboard(tl_api.skillkey[str(k)], 0)
                        return

    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Canina Village" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Grayclaw Forest":
                tl_api.teleport("Canina Village")
                return
            target = tl_api.get_sorted_list("Someone's Journal")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-150069.4375, 469415.96875, -34907.12890625, None)
            # tl_api.active_npc("Someone's Journal")
            tl_api.change_game_mode("Classic Mode enabled.")

            if tl_api.find_png("Action_Mode.bmp"):
                time.sleep(0.5)

            list1 = tl_api.get_sorted_list("Someone's Journal")
            if list1:
                print(len(list1))
                for li in list1:
                    if li.m_id > 0:
                        tl_api.af_api.api_FacingCoordinates(li.m_x, li.m_y, li.m_z-200)
                        tl_api.af_api.api_SelectObject(li.m_id)
                        tl_api.click_keyboard('f')
                        break
                time.sleep(1)
                tl_api.clear_chat(4)
            
            pass
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Canina Village" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Grayclaw Forest":
                tl_api.teleport("Canina Village")
                return
            target = tl_api.get_sorted_list("Bloodstain")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-158596.28125, 479377.75, -35781.62109375, None)
            tl_api.active_npc("Bloodstain")
            tl_api.clear_chat(4)

            pass
    if quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Canina Village" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Grayclaw Forest":
                tl_api.teleport("Canina Village")
                return
            # reply()
            target = tl_api.get_sorted_list("Scratch on Wood")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-160323.875, 481449.5, -35925.68359375, None)
            tl_api.active_npc("Scratch on Wood")
            tl_api.clear_chat(4)

            pass
    if quest_number == 4:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Canina Village" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Grayclaw Forest":
                tl_api.teleport("Canina Village")
                return
            # reply()
            target = tl_api.get_sorted_list("Bloodstain")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                tl_api.path_move_position(-164847.171875, 475904.6875, -35216.71875, None)
            tl_api.active_npc("Bloodstain")
            tl_api.clear_chat(4)
            pass