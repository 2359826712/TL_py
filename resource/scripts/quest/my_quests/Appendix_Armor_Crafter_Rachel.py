import time
from tlapi import TLApi
def execute_tasks(n,tl_api:TLApi):
    # print(f'附录任务：【Appendix ▶ Armor Crafter Rachel】---{n}')

    # 传送
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != 'Kastleton':
        tl_api.teleport('Kastleton')
        time.sleep(1)
        return

    if n == 1:
        point = [-475060,  569428, -49617]

        if tl_api.point_distance(*point) > 250:
            tl_api.path_move_position(*point)
            return

        print('===与Rachel对话===')
        tl_api.active_npc('Rachel') #2
        tl_api.click_keyboard('f')
        time.sleep(1)
        tl_api.clear_animation('f')
