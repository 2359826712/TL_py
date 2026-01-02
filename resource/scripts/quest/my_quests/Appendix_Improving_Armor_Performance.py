import time
from tlapi import TLApi
def execute_tasks(n,tl_api: TLApi):

    # print(f'附录任务：【Appendix ▶ Improving Armor Performance】---{n}')    
    # 关闭剧情UI
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.close_animation_ui()
        return

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != 'Kastleton':
        tl_api.teleport('Kastleton')
        time.sleep(2)
        return

    if n==1:
        print('===装备盔甲===')
        if not tl_api.is_equipment("Ironclad Plate Cuirass"):
            tl_api.wear_equipment("Ironclad Plate Cuirass", tl_api.af_api.api_GetLocalPlayer().m_weaponIndex)
            return

        print('===强化盔甲===')
        tl_api.strengthen_equipment({"Ironclad Plate Cuirass" : 1})
  