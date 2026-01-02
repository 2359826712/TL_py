import time
from tlapi import TLApi

def execute_tasks(n, tl_api: TLApi):
    print(f"主线任务：【A Girl's Gratitude】---{n}")

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != 'Kastleton':
        tl_api.teleport('Kastleton')
        time.sleep(2)
        return

    if n == 1:
        point_list=[
            [ -467400,  567671, -50017 ], # 杂货商
            [ -465302,  566369, -49998 ], # 与小女孩对话
        ]


        plist=tl_api.format_point(point_list)
        a=tl_api.get_nearest_point(plist)

        for i in range(a,len(point_list)):
            print(f'=======前往第{i+1}个坐标=======')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)

            if i == 1:
                print('===和小女孩对话===')
                tl_api.active_npc('Soiri')
                time.sleep(1)
                tl_api.clear_animation('f')


    if n == 2:
        point=[-465784,  539228, -40602]
        tl_api.path_move_position(*point)

        print('===与墓碑对话===')
        tl_api.active_npc("Henry's Tombstone")
        time.sleep(1)
        tl_api.clear_animation("esc")




