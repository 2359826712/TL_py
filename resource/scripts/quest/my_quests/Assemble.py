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
                tl_api.path_move_position(-357830.8125, 457842.1875, -41440.484375)
                tl_api.active_npc("Purelight Tower Library")
                tl_api.clear_chat(1)
                time.sleep(1)
                return "刷新"
            tl_api.clear_animation("f")
            return "刷新"
        return True

    def clear_animation():
        last = time.time()
        a = 0
        while True:
            if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                a = 0
                if tl_api.find_text("I'll go with Sophia.", 1):
                    time.sleep(0.5)
                tl_api.click_keyboard("f")
                if tl_api.find_png("other\\Esc_Skip_A.bmp"):
                    tl_api.click_keyboard("esc")
                    time.sleep(0.5)
            else:
                a = a + 1
                if a > 3:
                    break
            time.sleep(0.3)
            if time.time() - last >= 40:
                break
        time.sleep(1)

    def Dungeons():
        UI_list = [
            "Go inside with Sophia",
            "Find Henson at Shattered Temple",
            "I'll go with Sophia.",
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)


        point = [
            (-328239.25, 498008.65625, -51032.4609375),
            (-324637.625, 493263.5, -51025.14062561),
            (-324104.96875, 490337.6875, -50824.9453125),
            (-321511.53125, 487840.1875, -50635.1484375)
        ]
        if index_ui == 0:
            a = tl_api.format_point(point)
            index = tl_api.get_nearest_point(a)
            for k in range(index, len(a)):
                if tl_api.path_move_position(a[k].x, a[k].y, a[k].z) == False: return
            return "刷新"
        if index_ui == 1 or index_ui == 2:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                target = tl_api.get_sorted_list("Henson")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    if tl_api.path_move_position(-321511.53125, 487840.1875, -50635.1484375, None) == False: return
                tl_api.active_npc("Henson")
                time.sleep(1)
                tl_api.clear_chat(2)
                time.sleep(1)
                clear_animation()
            return "刷新"
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            clear_animation()

    if quest_number == 1 or quest_number == 2:
        if is_Disconnected() == "刷新": return
        if Dungeons() == "刷新": return
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            clear_animation()

