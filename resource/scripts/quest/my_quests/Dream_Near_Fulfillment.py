import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Dream Near Fulfillment】---{n}")

    def goto_fly():
        point=[-201965,612355,-43208]
        if tl_api.point_distance(*point)>500:
            tl_api.path_move_position(*point)
            time.sleep(1)
            return
        print('===钩锁===')
        tl_api.af_api.api_FacingCoordinates(-201329.03125, 612400.3125, -41822.73046875)
        time.sleep(0.8)
        tl_api.click_keyboard('f',0,1)
        time.sleep(1)
        print('===滑翔===')
        fly_point=[[-204627,611347,-42769]]
        time.sleep(2)
        tl_api.fly_moving(fly_point)
        time.sleep(2)


    if n==1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Moonlight Desert":
            tl_api.teleport("Moonlight Desert")
            time.sleep(2)
            return

        player=tl_api.af_api.api_GetLocalPlayer()

        point=[-204850,611252,-42759]

        print(abs(player.m_z-point[2]))
        if abs(player.m_z-point[2])>103:
            print('不在平台')
            goto_fly()
            return

        tl_api.path_move_position(*point)

        print('===对话Marcia===')
        tl_api.active_npc('Marcia')
        time.sleep(1)
        tl_api.clear_animation('f')