from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Monolith Wastelands":
        tl_api.teleport("Monolith Wastelands")
        return
    
    fly_point = [[-255462.734375, 662798.4375, -41291.4765625]]

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Monolith Wastelands":
        waypoint = tl_api.get_sorted_list("Waypoint")
        if waypoint and tl_api.target_distance(waypoint[0]) < 10:
            tl_api.fly_moving(fly_point)
            return
    
    point = [-269004.90625, 663164.5, -41176.80859375]

    if quest_number == 1:
        def Swashbuckler():
            flower = tl_api.get_sorted_list("Scarf-Wrapped Flame Swashbuckler")
            if flower and tl_api.target_distance(flower[0]) < 15:
                return True
            
        monster = tl_api.get_sorted_list("Scarf-Wrapped Flame Swashbuckler")
        if not monster:
            tl_api.path_move_position(*point, Swashbuckler)
            return

        tl_api.attack_target(monster[0])
        time.sleep(1)
        tl_api.hit_hatred_monster()
        time.sleep(1)

    