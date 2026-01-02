# -*- coding: utf-8 -*-
import time
from tlapi import TLApi


def execute_tasks(quest_number, tl_api: TLApi):

    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
                tl_api.teleport("Starlight Observatory Ruins")
                return
            tl_api.path_move_position(-344768.6875, 557485.375, -40193.2734375, None)
            time.sleep(0.5)
            tl_api.active_npc("Ariella")
            time.sleep(1)
            tl_api.clear_animation("f")

    elif quest_number == 2:
        print(f"my_z : {tl_api.af_api.api_GetLocalPlayer().m_z}")
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            return
        if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>abs(-40271.91796875):
            tl_api.teleport("Starlight Observatory Ruins")
            return
        if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>abs(-39241): # -340817.03125, 552746.625, -39141.921875
            print("第一个石柱下面")
            def my_mz():
                if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>abs(-40271.91796875):
                    return True
                return False
            
            if tl_api.point_distance(-341352.90625, 553471.1875, -40191.91796875,n=1) > 200:
                print("前往第一个钩锁点")
                tl_api.path_move_position(-341352.90625, 553471.1875, -40191.91796875,my_mz)
                return
            print("钩第一个钩锁")
            tl_api.use_grap_ring("Piton",0)
            time.sleep(1)
            return
        if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>abs(-38009): # -339073.8125, 553231.0625, -37909.72265625
            print("第二个石柱下面")
            move_point=[
                [-340680.1875, 552655.4375, -39141.921875],
                [-339914.15625, 552910, -39114.46484375]
            ]
            if tl_api.point_distance(*move_point[1], n=3) > 200:
                print("前往第二个钩锁点")
                move_list = tl_api.format_point(move_point)
                a = tl_api.get_nearest_point(move_list)
                for k in range(a,len(move_list)):
                    tl_api.move_position(*move_point[k])
                return
            print("钩第二个钩锁")
            if not tl_api.use_grap_ring("Piton",0):
                tl_api.click_keyboard("s",1)
                time.sleep(0.5)
                tl_api.click_keyboard("s",2)
            time.sleep(1)
            return
        if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>abs(-36592):# -337958.6875, 552700, -36492.06640625
            print("第三个石柱下面")
            print("钩第三个钩锁")
            tl_api.use_grap_ring("Piton",1)
            time.sleep(1)
            return
        tl_api.active_npc("Mystic Globe")
        tl_api.wait_for_active()

