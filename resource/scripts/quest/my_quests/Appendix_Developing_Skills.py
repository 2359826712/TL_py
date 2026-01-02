import time
from tlapi import TLApi
def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Appendix ▶ Developing Skills】---{n}")

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != 'Kastleton':
        tl_api.teleport('Kastleton')
        time.sleep(2)
        return

    if n==1:
        point=[-476974, 564739, -49616]

        if tl_api.point_distance(*point)>500:
            tl_api.path_move_position(*point)
            return

        print('===与Adrian对话===')
        tl_api.active_npc('Adrian') #2
        tl_api.click_keyboard('f')
        time.sleep(1)
        tl_api.clear_animation('f')
        time.sleep(1)

        print('===打开通知界面H===')
        tl_api.click_keyboard('h',2,True)
