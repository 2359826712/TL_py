# -*- coding: utf-8 -*-
import time


def execute_tasks(quest_number, tl_api):

    if quest_number == 1:
        def collection_time(number):
            for i in range(0, number):
                objects = tl_api.get_active_list()
                if len(objects) > 0:
                    for obj in objects:
                        tl_api.attack_target(obj)
                    break
                lists2 = tl_api.get_sorted_list("Cluster of Spider Eggs")
                if len(lists2) > 0:
                    if tl_api.target_distance(lists2[0]) > 2:
                        break
                time.sleep(0.1)

        def callback():
            lists1 = tl_api.get_sorted_list("Cluster of Spider Eggs")
            if len(lists1) > 0:
                for k1 in lists1:
                        if tl_api.target_distance(k1) < 2:
                            return True
            return False
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Carmine Forest":
                tl_api.teleport("Carmine Forest")
                return
            lists = tl_api.get_sorted_list("Cluster of Spider Eggs")
            if len(lists) > 0:
                for k in lists:
                    tl_api.path_move_position(k.m_x, k.m_y, k.m_z, callback)
                    time.sleep(0.2)
                    tl_api.active_npc("Cluster of Spider Eggs")
                    collection_time(30)
                    break
                pass
        pass