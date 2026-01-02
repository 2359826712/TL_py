import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Moonlight Desert":
        tl_api.teleport("Moonlight Desert")
        return
    
    if n==1:
        point_list=[-170076 ,554066,-41263]
    
        if tl_api.point_distance(*point_list, n=3) > 10000:
            tl_api.path_move_position(*point_list)
            return

        abc=[
            [-167941,555343,-41297],
            [-171856,552263,-41330],
            [-169655,551674,-41344],
        ]

        tl_api.gather_item("Round Cactus", 5, abc)
