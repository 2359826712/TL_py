import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if n == 1:
        p_list = [
            # [-466428.1875, 562536.125, -50007.91015625],
            # [-466429.03125, 563019.0625, -50016.60546875],
            # [-465084.59375, 563086.75, -50016.60546875],
            # [-464961.5, 566148.4375, -50029.1015625],
            # [-463253, 567156, -49910]
            [-465186, 562595, -49811], # 0
            [-466527, 562567, -50007], # 1
            [-466536, 563006, -50016], # 2
            [-465151, 563035, -50016], # 3
            [-465043, 564457, -50020], # 4
            [-464939, 566254, -50029], # 5
            [-463283, 567209, -49910], # 6
        ]
        p_list = tl_api.format_point(p_list)
        a = tl_api.get_nearest_point(p_list, m=3)
        for k in range(a, len(p_list)):
            print(k)
            if not tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z) : return
            if k == 6:
                time.sleep(0.1)
                tl_api.active_npc("Grace")
                time.sleep(0.1)
                tl_api.clear_chat(4)
                tl_api.clear_animation("f")
                

    if n == 2:
        positions = [
            [-464988.28125, 563302.375, -50016.60546875],
            [-463599, 570010, -50001],
        ]
        tl_api.list_move(positions)

        time.sleep(0.1)
        tl_api.active_npc("Waypoint")
        time.sleep(2)
        tl_api.clear_animation("esc")

    if n == 3:
        positions = [
            [-438171.5625, 563024.875, -48935.00390625],
            [-431824, 565418, -48694]
        ]
        tl_api.list_move(positions)
        time.sleep(0.1)
        tl_api.active_npc("Waypoint",active=True)
        time.sleep(2)
        tl_api.clear_animation("esc")
        time.sleep(0.5)
