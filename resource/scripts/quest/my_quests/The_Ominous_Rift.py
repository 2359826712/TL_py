import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    skill_list = {
        "Ascending Slash": 6,
        "DaVinci's Courage": 6,
        "Death Blow": 6,
        "Nature's Blessing": 6,
        "Earth's Blessing": 6,
        "Robust Constitution": 6,
        "Strafing": 6,
        "Stunning Blow": 6,
        "Valiant Brawl": 6
    }

    def goto_dungeon():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Deserted Storage", "Moonlight Desert"):
            tl_api.teleport("Moonlight Desert")
            return
        point = [
            [-159058, 602701, -43505],
            [-157104, 603004, -43112],  # 1 开门
            [-156875, 602879, -43111],
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if not tl_api.path_move_position(a[k].x, a[k].y, a[k].z): return
            if k == 1:
                tl_api.add_attribute_points(1)
                time.sleep(1)
                tl_api.dissolve_inventory_item()
                time.sleep(1)
                # tl_api.skill_switch()
                time.sleep(1)
                tl_api.active_npc("Deserted Storage")
                tl_api.clear_animation(esc=False)
                time.sleep(1)

    if not tl_api.in_dungeon():
        goto_dungeon()
        return

    if quest_number == 1:
        point = [
            [-155676, 601378, -43116],  # 0 打怪
            [-155359, 601119, -43117],  # 1 对话
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if not tl_api.path_move_position(a[k].x, a[k].y, a[k].z): return
            if k == 0:
                print("打怪")
                time.sleep(10)
                monsterList = tl_api.get_sorted_list(["Imp Lancer", "Enchanted Imp Lancer"])
                if monsterList:
                    for monster in monsterList:
                        tl_api.attack_target(monster)
            elif k == 1:
                tl_api.hit_hatred_monster()
                time.sleep(1)
                tl_api.active_npc("Lukas", z=200)
                time.sleep(1)
                tl_api.clear_animation('f', esc=False)
    if quest_number == 2:
        point = [
            [-155359, 601119, -43117],  # 0 对话
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if k == 0:
                time.sleep(1)
                tl_api.active_npc("Lukas")
                time.sleep(1)
                tl_api.clear_animation(esc=False)
    if quest_number == 3:
        point = [
            [-155864, 602658, -43112],
            [-155359, 601119, -43117],
            [-155782, 600673, -43116],  # 2  打怪
            [-156370, 599209, -43100],  # 3  交互
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if not tl_api.path_move_position(a[k].x, a[k].y, a[k].z): return
            if k == 2:
                time.sleep(2)
                monsterList = tl_api.get_sorted_list(["Imp Lancer", "Enchanted Imp Lancer"])
                if monsterList:
                    for monster in monsterList:
                        tl_api.attack_target(monster)
            elif k == 3:
                tl_api.hit_hatred_monster()
                time.sleep(1)
                tl_api.active_npc("Dimensional Rift")
                time.sleep(1)
                tl_api.clear_chat(5)
                time.sleep(2)
    if quest_number == 4:
        ui_list4 = [
            "Seal the Dimensional Rift in the Deserted",
            "Guard Post in the Deserted Storage",
        ]
        index = tl_api.serach_ui(ui_list4)
        point = [
            [-155864, 602658, -43112],
            [-155050, 601121, -43117],  # 1 对话
            [-155782, 600673, -43116],
            [-155006.890625, 601238.375, -43116.79296875],  # 3 对话
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if not tl_api.path_move_position(a[k].x, a[k].y, a[k].z): return
            if k == 1 or k == 3:
                time.sleep(2)
                if index == 0:
                    tl_api.path_move_position(-155782, 600673, -43116)
                    time.sleep(2)
                    tl_api.hit_hatred_monster()
                    time.sleep(1)
                    tl_api.active_npc("Dimensional Rift")
                    time.sleep(1)
                    tl_api.clear_chat(5)
                    time.sleep(2)
                if index == 1:
                    for i in range(0, 10):
                        tl_api.active_npc("Lukas", z=200)
                        time.sleep(2)
                        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                            tl_api.clear_animation("f", esc=False)
                            return
                    return
