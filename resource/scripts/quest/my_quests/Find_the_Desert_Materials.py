from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    # 超范围传送
    point = [-247570.671875, 608421.125, -44197.90625]
    if tl_api.point_distance(*point, n=3) > 14700 and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
        print("超范围传送")
        tl_api.teleport("Vienta Village")
        return
    
    def task_attack(name):
        def callback():
            mon = tl_api.get_sorted_list(name)
            if mon and tl_api.target_distance(mon[0]) < 10:
                return True
        
        monster = tl_api.get_sorted_list(name)
        if not monster:
            tl_api.path_move_position(*point, callback)
            return

        tl_api.attack_target(monster[0])

    if quest_number == 1:
        task_attack("Fanged Desert Flower")
        tl_api.hit_hatred_monster()
          
    if quest_number == 2:
        task_attack("Desert Cobra")
        tl_api.hit_hatred_monster()



