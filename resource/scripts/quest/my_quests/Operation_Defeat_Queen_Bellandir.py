import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Operation: Defeat Queen Bellandir】---{n}")

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Moonlight Desert":
        tl_api.teleport("Moonlight Desert")
        time.sleep(2)
        return

    if n==1:
        point_list=[
            [-208566,609766,-44981],
            [-201965,612355,-43208],
            [-204850,611252,-42759]
        ]

        plist=tl_api.format_point(point_list)

        for i in range(len(plist)):
            print(f'前往第{i+1}个坐标')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)
            if i==1:
                print('===钩锁===')
                tl_api.click_keyboard('f',0,1)
                time.sleep(1)
                print('===滑翔===')
                fly_point=[[-204627,611347,-42769]]
                time.sleep(2)
                tl_api.fly_moving(fly_point)
                time.sleep(2)


            if i==2:
                print('===对话Marcia===')
                tl_api.active_npc('Marcia')
                time.sleep(1)
                tl_api.clear_animation('f')
