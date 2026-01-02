import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    def chang_move(number):
        tl_api.click_keyboard("shift")
        time.sleep(0.2)
        tl_api.click_keyboard('w', 1)
        time.sleep(number)
        tl_api.click_keyboard("w", 2)
    def goto_dungeon():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Library of Knowledge", "Sanctuary Oasis"):
            tl_api.teleport("Sanctuary Oasis")
            return
        point = [
            [-132505, 578822, -41760],
            [-136658.703125, 579269.25, -41769.80859375],
            [-136328.3125, 581680.75, -41284.3984375],
            [-137823.34375, 582967.1875, -41113.46875],
            [-137676.0625, 583669.4375, -40463.13671875],
            [-137386, 584505, -40330],
            [-135223, 585129, -40879],
            [-134671, 585961, -40957],  # 7 变狼
            [-133890, 586991, -41147],
            [-133512, 587376, -41246],  # 9 交互
            [-133306, 587812, -41298],
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if not tl_api.move_position(a[k].x, a[k].y, a[k].z): return
            if k == 1:
                time.sleep(1)
                tl_api.add_attribute_points(3)
                time.sleep(1)
                tl_api.add_attribute_points(2)
                time.sleep(1)
                # tl_api.skill_update(skill_list)
            elif k == 7:
                tl_api.af_api.api_FacingCoordinates(a[k + 1].x, a[k + 1].y, a[k + 1].z)
                time.sleep(0.5)
                chang_move(1)
            elif k == 9:
                time.sleep(0.5)
                tl_api.active_npc("Library of Knowledge")
                time.sleep(0.5)
                tl_api.clear_chat(5)
                tl_api.clear_animation()
                time.sleep(1)
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Library of Knowledge":
                    return

    if not tl_api.in_dungeon():
        goto_dungeon()
        return
    if quest_number == 1:
        ui_list1=[
            "Investigate the hidden device in the Library of Knowledge",
            "find the library's hidden secret",
            "Move to the Central Magic Circle",
            "Investigate the Central Magic Circle",
            "0/3",
            "1/3",
            "2/3",
        ]
        index=tl_api.serach_ui(ui_list1)
        if index == 0:
            tl_api.path_move_position(-132027.1875, 589190.4375, -41244.484375)
            time.sleep(0.5)
            tl_api.active_npc("Magic Circle")
            time.sleep(0.5)
            tl_api.clear_chat(3)
            tl_api.click_keyboard('w')
            return
        if index == 1:
            tl_api.path_move_position(-132027.1875, 589190.4375, -41244.484375)
            time.sleep(0.5)
            return
        if index == 2:
            time.sleep(1)
            tl_api.path_move_position(-131867.84375, 589411.75, -41244.484375)
            time.sleep(1)
            tl_api.active_npc("Magic Circle")
            tl_api.clear_animation('esc', esc=False)
            return
        if index == 3:
            tl_api.path_move_position(-131867.84375, 589411.75, -41244.484375)
            time.sleep(1)
            tl_api.active_npc("Magic Circle")
            time.sleep(1)
            tl_api.clear_chat(3)
            time.sleep(1)
            tl_api.clear_animation('esc', esc=False)
            return
        if index == 4:
            tl_api.path_move_position(-133486.65625, 590491.125, -41297.67578125)
            time.sleep(1)
            tl_api.active_npc("Goat Statue", z=300)
            time.sleep(1)
            tl_api.clear_chat(2)
            return
        if index == 5:
            tl_api.path_move_position(-132565.265625, 591268.0625, -41297.67578125)
            time.sleep(1)
            tl_api.active_npc("Angel Statue", z=300)
            time.sleep(1)
            tl_api.clear_chat(2)
            return
        if index == 6:
            tl_api.path_move_position(-131501.90625, 587641.9375, -41344.484375)
            time.sleep(1)
            tl_api.active_npc("Eagle Statue", z=300)
            time.sleep(1)
            tl_api.clear_chat(2)
            return
    if quest_number == 2:
        point = [
            [-131227.640625, 590228.4375, -41244.484375],
            [-129823.8359375, 591969.8125, -41174.609375],
            [-129576.3828125, 591881.75, -41174.609375],  # 2 交互
            [-130025.1640625, 592219.25, -41174.609375],
            [-129757.1953125, 592574.25, -41174.609375],  # 4 交互
            [-129452.4375, 592299.0, -41174.609375],  # 5 交互
        ]

        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if not tl_api.move_position(a[k].x, a[k].y, a[k].z): return
            if k == 2:
                time.sleep(0.5)
                tl_api.active_npc("Journal #14", z=200)
                time.sleep(2)
                tl_api.clear_animation(esc=False)
            elif k == 4:
                time.sleep(0.5)
                tl_api.active_npc("Journal #4776", z=200)
                time.sleep(2)
                tl_api.clear_animation(esc=False)
            elif k == 5:
                time.sleep(0.5)
                tl_api.active_npc("Journal #4803", z=200)
                time.sleep(2)
                tl_api.clear_animation(esc=False)
                if tl_api.find_text("Investigate the log that the demon left behind"):
                    tl_api.teleport("B")
                    time.sleep(1)
                    return
