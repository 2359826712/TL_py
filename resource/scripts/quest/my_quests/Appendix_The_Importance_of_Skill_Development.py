import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    # print(f"主线任务：【Appendix ▶ The Importance of Skill Development】---{n}")
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != 'Kastleton':
        tl_api.teleport('Kastleton')
        time.sleep(2)
        return

    if not tl_api.get_sorted_list("Adrian"):
        point=[-476974, 564739, -49616]
        tl_api.path_move_position(*point)
        return

    if n==1:
        # Skill Research
        if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            print('===对话阿德里安===')
            tl_api.active_npc('Adrian') #2
            time.sleep(1)
            return

        if tl_api.find_text("Craft"):
            print('===制作技能书===')
            tl_api.find_text("Craft", 1)
            time.sleep(1)
            tl_api.find_text("Click to continue", 1)
            tl_api.clear_animation('esc')
            return

    if n==2:
        print('===对话阿德里安2===')
        tl_api.active_npc('Adrian',) #2
        time.sleep(0.5)
        tl_api.click_keyboard('f')
        time.sleep(1)
        tl_api.clear_animation('f')

