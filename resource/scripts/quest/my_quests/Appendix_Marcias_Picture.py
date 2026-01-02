import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    # print(f"附录任务：【Appendix ▶ Marcia's Picture】---{n}")
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Moonlight Desert":
        tl_api.teleport("Moonlight Desert")
        time.sleep(2)
        return

    # 移动去Marcia
    def move_to_marcia():
        point_list = [
            [-208566,609766,-44981],
            [-201965,612355,-43208],
            [-204821,611291,-42759],
        ]

        for k, point in enumerate(point_list):
            print(f'前往第{k+1}个坐标')
            if not tl_api.path_move_position(*point):
                return

            if k == 1:
                print('===钩锁===')
                tl_api.af_api.api_FacingCoordinates(-201329.03125, 612400.3125, -41822.73046875)
                time.sleep(0.8)
                tl_api.click_keyboard('f')
                time.sleep(1)
                print('===滑翔===')
                fly_point=[[-204627,611347,-42769]]
                time.sleep(2)
                tl_api.fly_moving(fly_point)
                time.sleep(2)


    if n==1:
        point_list = [
            [-208566,609766,-44981],
            [-201965,612355,-43208],
            [-204821,611291,-42759],
        ]

        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return

        if tl_api.point_distance(*point_list[2], n=3) > 200:
            move_to_marcia()
            return


        print('===对话Marcia===')
        tl_api.active_npc('Marcia', active=True, z=200)
        time.sleep(1)
        tl_api.clear_animation('f')

    if n==2:
        
        point_list = [
            [-200136.625, 614070.3125, -41724.5234375],
            [-204821,611291,-42759],
        ]
        
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        
        if tl_api.point_distance(*point_list[1], n=3) > 200:
            move_to_marcia()
            return

        print('===对话Marcia===')
        tl_api.active_npc('Marcia', active=True, z=200)
        time.sleep(1)
        tl_api.clear_animation('f')



        