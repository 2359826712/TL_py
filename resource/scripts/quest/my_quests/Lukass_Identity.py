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

    skill_list = {
        "Ascending Slash" : 6,
        "DaVinci's Courage" : 6,
        "Death Blow" : 6,
        "Nature's Blessing" : 6,
        "Earth's Blessing" : 6,
        "Robust Constitution" : 6,
        "Strafing" : 6,
        "Stunning Blow" : 6,
        "Valiant Brawl" : 6,
    }
    def goto_dungeon():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Library of Knowledge","Sanctuary Oasis"):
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
       pass
    if quest_number == 2:
        if not tl_api.move_position(-131997, 589278, -41344): return
        time.sleep(0.5)
        tl_api.active_npc("Lukas")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)
    if quest_number == 3:
        if not tl_api.move_position(-132074, 589155, -41345): return
        time.sleep(0.5)
        monster = tl_api.get_sorted_list("Havres")
        if monster:
            tl_api.attack_target(monster[0])
