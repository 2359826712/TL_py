import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Miracle in the Sandstorm】---{n}")

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Moonlight Desert":
        tl_api.teleport("Moonlight Desert")
        time.sleep(2)
        return

    if n==1:
        point=[-205559.1875, 613011.9375, -43241.52734375]


        tl_api.path_move_position(*point)
        # 交互方法1-正常交互
        tl_api.active_npc("Infinity Wheel")
        time.sleep(3.5)
        tl_api.clear_animation('esc')

        # 交互方法2-拉高视角
        try:
            iw=tl_api.get_sorted_list('Infinity Wheel')
            if iw:
                print('===交互Infinity Wheel===')
                tl_api.af_api.api_FacingCoordinates(iw.m_x, iw.m_y, iw.m_z-500)
                time.sleep(0.3)
                tl_api.click_keyboard('f',0,2)
                time.sleep(3.5)
                tl_api.clear_animation('esc')
        except:
            return