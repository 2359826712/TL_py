# -*- coding: utf-8 -*-
from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):
    def is_Disconnected():
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return "刷新"
        if "Purelight Tower" not in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8:
            tl_api.teleport("Purelight Tower")
            return "刷新"
        if not tl_api.in_dungeon():
            tl_api.path_move_position(-357830.8125, 457842.1875, -41440.484375)
            tl_api.active_npc("Purelight Tower Library")
            tl_api.clear_chat(1)
            time.sleep(1)
            return "刷新"
        return True
    
    
    if quest_number == 1:
        def sophia_dis():
            target = tl_api.get_sorted_list("Sophia")
            if not target or tl_api.target_distance(target[0]) < 2.5:
                return True
            return False
        point = [
            (-358007.28125, 456550.03125, -29675.41015625),
            (-353921.78125, 453950.71875, -27338.73046875)
        ]
        if is_Disconnected() == "刷新": return
        if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>abs( -27768.755859375):
            if tl_api.get_sorted_list("Sophia"):
                sophia = tl_api.get_sorted_list("Sophia")
                tl_api.path_move_position_a(sophia[0].m_x,sophia[0].m_y,sophia[0].m_z, sophia_dis)
                return
            # for i, p in enumerate(point):
            #     if tl_api.path_move_position(p[0], p[1], p[2]) == False: return
            #     if i == 0:
            #         time.sleep(5)
            # return
        objects = tl_api.get_sorted_list("Arkeum Shadowmancer")
        if objects:
            for obj in objects:
                tl_api.attack_target(obj)

    if quest_number == 2:
        if is_Disconnected() == "刷新": return
        if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            target = tl_api.get_sorted_list("Sophia")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                if tl_api.path_move_position(-354829.09375, 456880.8125, -27337.05078125, None) == False: return
            tl_api.active_npc("Sophia")
            tl_api.clear_chat(2)
            time.sleep(1)
        tl_api.clear_animation("f")
        pass
    if quest_number == 3:
        if is_Disconnected() == "刷新": return
        if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            target = tl_api.get_sorted_list("Clay")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                if tl_api.path_move_position(-354476.90625, 456728.6875, -27336.92578125, None) == False: return
            tl_api.active_npc("Clay")
            tl_api.clear_chat(2)
            time.sleep(1)
        tl_api.clear_animation("f")
    if quest_number == 4:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "???":
            return 
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Purelight Tower", "Purelight Tower 1F"):
            tl_api.teleport("Purelight Tower")
            time.sleep(1)
            return
        tl_api.path_move_position(-357830.8125, 457842.1875, -41440.484375)
        tl_api.active_npc("Purelight Tower Library")
        tl_api.clear_chat(1)
        time.sleep(1)
        tl_api.clear_animation("esc")
        