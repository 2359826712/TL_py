import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")

    def end_move():
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            return True
        return False
    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        
        if tl_api.point_distance(-778211.8125, 576475.9375, -40608.21875) > 200:
            tl_api.path_move_position(-778211.8125, 576475.9375, -40608.21875, end_move)
            return
        
        tl_api.active_npc("Whispering Amitoi")
        tl_api.clear_animation("f")
        

    if n == 2:
        p_list = [
            [-778678, 580706, -39050],
            [-778349, 580748, -39050]
        ]
        p_list = tl_api.format_point(p_list)
        a = tl_api.get_nearest_point(p_list)
        for k in range(a, len(p_list)):
            print(k)
            if not tl_api.path_move_position(p_list[k].x, p_list[k].y, p_list[k].z): return
            if k == 1:
                tl_api.active_npc("Lottie")
                time.sleep(0.1)
                tl_api.clear_animation("f")

    if n == 3:
        tl_api.path_move_position(-770281.75, 580787.125, -38349.6015625)
        time.sleep(0.1)
        tl_api.active_npc("Clay")
        time.sleep(1)
        tl_api.clear_animation("f")

    if n == 4:
        def end_Lunar():
            Lunar = tl_api.get_sorted_list("Lunar-0")
            if Lunar and tl_api.target_distance(Lunar[0]) < 2.5:
                return True
            return False
        Lunar = tl_api.get_sorted_list("Lunar-0")
        if Lunar:
            if tl_api.target_distance(Lunar[0]) > 10:
                tl_api.path_move_position(Lunar[0].m_x, Lunar[0].m_y, Lunar[0].m_z, end_Lunar)
            time.sleep(0.5)
            tl_api.active_npc("Lunar-0")
            time.sleep(5)
            tl_api.clear_animation("f")
