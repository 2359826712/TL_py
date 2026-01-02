import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【The Relieved Aide】---{n}")

    if n==1:
        point= [
            [-454558.0, 553695.0, -46915.0],
            [-455317.5625, 553521.25, -46754.36328125]
        ]  #  询问猎狼大会

        # 传送
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Kastleton"):
            tl_api.teleport('Kastleton')
            time.sleep(2)
            return

        if tl_api.point_distance(*point[1], n=3) > 200:
            if not tl_api.path_move_position(*point[0]): return
            if not tl_api.move_position(*point[1]): return
            return

        print('===Dave对话===')
        tl_api.active_npc('Dave')
        time.sleep(1)
        tl_api.clear_animation('f')




