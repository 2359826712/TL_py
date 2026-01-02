import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    def use_grap_ring(ring_name, rin_number):
        # 切换为经典模式
        tl_api.change_game_mode("Classic Mode enabled.")
        z = 0
        ring_list = tl_api.get_sorted_list(ring_name)
        current_time = time.time()
        if tl_api.af_api.api_GetLocalPlayer():
            z = tl_api.af_api.api_GetLocalPlayer().m_z

        for i in range(0, 5):
            if not tl_api.af_api.api_GetLocalPlayer():
                time.sleep(0.5)
                continue
            if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                return
            if z < tl_api.af_api.api_GetLocalPlayer().m_z:
                return
            time.sleep(0.5)
            
            tl_api.af_api.api_SelectObject(ring_list[rin_number].m_id)
            time.sleep(0.5)
            tl_api.click_keyboard('f')
            time.sleep(1)
            if time.time() - current_time > 5:
                print("钩锁失败")
                return

    if n == 1:
        point = [-872471.375, 591261.5, -48480.22265625]

        if tl_api.point_distance(*point) > 200:
            tl_api.path_move_position(*point)

    if n == 2:
        lottie = tl_api.get_sorted_list("Lottie")
        if lottie and tl_api.target_distance(lottie[0]) > 8:
            tl_api.move_position(-872546.6875, 591443.8125, -48488.171875)
            time.sleep(0.5)
            use_grap_ring("Piton", 0)
            time.sleep(3)
            return
        time.sleep(1)
        print("等待使用钩锁")