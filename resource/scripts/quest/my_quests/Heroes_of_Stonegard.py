from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    # 传送区域
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
        tl_api.teleport("Vienta Village")
        return
    
    if quest_number == 1:
        p1 = [
            [-273197.1875, 603899.75, -40453.046875],
            [-274988.15625, 602668.75, -40278.63671875],
            [-275798.84375, 604463.0625, -40291.54296875],
        ]
        # 超范围传送
        if tl_api.point_distance(*p1[0]) > 3000:
            tl_api.path_move_position(*p1[0])
            return
        
        fp = tl_api.format_point(p1)
        a = tl_api.get_nearest_point(fp)
        
        if tl_api.point_distance(*p1[2], n=3) > 200:
            for k in range(a, len(p1)):
                tl_api.move_position(*p1[k])
            
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return

        if tl_api.find_text("This is a tower someone built with care."):
            tl_api.clear_chat(2)
            return

        tl_api.active_npc("Old Stone Tower", active=True, z=200)
  

    if quest_number == 2:
        p2 = [
            [-274929.46875, 604921.25, -40284.86328125],
            [-273418.46875, 605575.25, -40683.15625],
            [-273247.90625, 604088, -40453.125],
        ]

        # 超范围移动
        if tl_api.point_distance(*p2[len(p2)-1]) > 3000:
            tl_api.path_move_position(*p2[len(p2)-1])
            return
        
        fp = tl_api.format_point(p2)
        a = tl_api.get_nearest_point(fp)
        if tl_api.point_distance(*p2[2], n=3) > 200:
            for k in range(a, len(p2)):
                print(k)
                tl_api.move_position(*p2[k])

        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f", esc=True)
            return
        
        tl_api.active_npc("Infinity Wheel", active=True, z=200)


    