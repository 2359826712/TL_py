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
                if tl_api.point_distance(-357830.8125, 457842.1875, -41440.484375,n=1) > 200:
                    tl_api.path_move_position(-357830.8125, 457842.1875, -41440.484375)
                    return "刷新"
                    # tl_api.teleport("Purelight Tower")
                tl_api.active_npc("Purelight Tower Library")
                tl_api.clear_chat(1)
            tl_api.clear_animation("f")
            return "刷新"
        return True
    UI_list = [
        "Move to upper levels of Purelight Tower with ally"
    ]
    index_ui = tl_api.serach_ui(UI_list)
    print(index_ui)
    if index_ui == 0:
        if tl_api.move_position(-356043.5625, 455225.125, -41332.44140625) == False: return
        time.sleep(5)

    # if tl_api.clear_tips_ui():
    #     time.sleep(0.5)

    if quest_number == 1:
        if is_Disconnected() == "刷新":return
        objects = tl_api.get_sorted_list("Arkeum")
        if objects:
            for obj in objects:
                distance = tl_api.target_distance(obj)
                if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                    return
                if distance<50 and abs(obj.m_z) > abs(-40829.921875) :
                    tl_api.attack_target(obj)
    if quest_number == 2:
        if is_Disconnected() == "刷新":return
        objects = tl_api.get_sorted_list("Clay")
        if objects:
            if tl_api.path_move_position(objects[0].m_x, objects[0].m_y, objects[0].m_z) == False: return
            time.sleep(2)
        tl_api.clear_animation("f")
