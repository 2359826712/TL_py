import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Golden Rye Pastures":
        tl_api.teleport("Golden Rye Pastures")
        return
    
    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return

        point = [
            [-423830.875, 561948.25, -47116.171875],
            [-416983, 563306.75, -46797.609375],
        ]
        if tl_api.point_distance(*point[len(point)-1]) > 200:
            p_list = tl_api.format_point(point)
            a = tl_api.get_nearest_point(p_list)
            for k in range(a, len(point)):
                tl_api.path_move_position(*point[k])
            # tl_api.path_move_position(*point)
            return
        
        tl_api.hit_hatred_monster()
        time.sleep(0.1)
        tl_api.active_npc("Oliver")

