import time
from tlapi import TLApi
def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【The Help of a Likeable Artisan】---{n}")

    if n == 1:
        # 传送
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Kastleton"):
            tl_api.teleport('Kastleton')
            time.sleep(2)
            return

        point=[-466260, 565889,-49914]

        if tl_api.point_distance(*point)>250:
            tl_api.path_move_position(*point)
            return

        print('===对话Thomas===')
        tl_api.active_npc('Thomas')
        time.sleep(1)
        tl_api.clear_animation('f')
