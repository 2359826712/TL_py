import time
from tlapi.tlapi import TLApi

def execute_tasks(quest_number, tl_api:TLApi):

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Urstella Fields","Starlight Observatory Ruins"):
        tl_api.teleport("Starlight Observatory Ruins")
        return
    

    def attack_target(point, name):
        def callable():
            mos = tl_api.get_sorted_list(name)
            if mos:
                return True
            return False
        mos = tl_api.get_sorted_list(name)
        if mos:
            tl_api.attack_target(mos[0])
            tl_api.hit_hatred_monster()
        else:
            for k,v in enumerate(point):
                tl_api.path_move_position(*v,callable) 

    point = [
        [[-362439.6875, 563825.625, -45924.18359375]]
    ]
    name = ["Goblin Agitator","Goblin Fighter","Goblin Butcher","Goblin Strongarm","Giant Goblin Butcher"]

    attack_target(point, name)
    

    