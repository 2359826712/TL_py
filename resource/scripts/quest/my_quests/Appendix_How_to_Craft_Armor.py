import time
from tlapi import TLApi
def execute_tasks(n,tl_api: TLApi):
    # print(f'附录任务：【Appendix ▶ How to Craft Armor】---{n}')

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != 'Kastleton':
        tl_api.teleport('Kastleton')
        time.sleep(2)
        return

    if n==1:
        print('制作防具')
        if not tl_api.item_is_got("Ironclad Plate Cuirass"):
            tl_api.make_equipment("Rachel", "Armor", "Chest", "Ironclad Plate Cuirass")

    if n==2:
        point = [-475127.0625, 569169, -49616.60546875]
        if tl_api.point_distance(*point, n=3) > 200:
            tl_api.path_move_position(*point)
            return
        tl_api.active_npc('Rachel') #2
        tl_api.click_keyboard('f')
        time.sleep(1)
        tl_api.clear_animation('f')
