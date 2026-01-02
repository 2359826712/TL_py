import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    # 快速移动A
    def change_moveA(number):
        tl_api.click_keyboard("shift")
        time.sleep(0.2)
        tl_api.click_keyboard("w", 1)
        time.sleep(number)
        tl_api.click_keyboard("w", 2)

    def attack():
        m_list = tl_api.get_sorted_list(20)
        if m_list:
            tl_api.attack_target(m_list[0])

    if n == 1:
        p_list = [
            [-878875, 590374, -47328],
            [-880058, 589558, -47295],
            [-880192, 589051, -47297],
            [-881925, 586988, -47352],
            [-881067, 584632, -47357],
            [-880312, 584224, -47437],
        ]
        p_list = tl_api.format_point(p_list)
        a = tl_api.get_nearest_point(p_list)
        for k in range(a, len(p_list)):
            tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z)
            if k == 0:
                tl_api.af_api.api_FacingCoordinates(p_list[k + 1].x, p_list[k + 1].y, p_list[k + 1].z)
                change_moveA(1)
            if k == 5:
                mos = tl_api.get_sorted_list("Black Mitran",distance=30)
                if mos:
                    tl_api.attack_target(mos[0])
                pass
        
        if tl_api.point_distance(-872546.6875, 591443.8125, -48488.171875, n=3) <= 1000:
            tl_api.move_position(-872546.6875, 591443.8125, -48488.171875)
            time.sleep(0.5)
            tl_api.use_grap_ring("Piton", 0)
            time.sleep(3)


    if n == 2:
        # 获取npc攻击目标
        def get_npc_target(target_id=None):
            if not target_id:
                return False
            for target in tl_api.af_api.api_getRangeActors():
                if target.m_id == target_id:
                    return target
            return False

        def lottie_end():
            lottie = tl_api.get_sorted_list(["Lottie"])
            if lottie and tl_api.target_distance(lottie[0]) <= 2:
                return True
            if tl_api.get_sorted_list("Black Mitran", distance=30):
                return True
            return False

        lottie = tl_api.get_sorted_list(["Lottie"])
        if not lottie:
            print("未找到 lottie")
            return
        monster = tl_api.get_sorted_list("Black Mitran", distance=30)
        if not monster:
            tl_api.path_move_position(lottie[0].m_x, lottie[0].m_y, lottie[0].m_z, lottie_end)
            return
        tl_api.attack_target(monster[0])


    if n == 3:
        tl_api.path_move_position(-855615.0625, 577183.5, -48799.1015625)
        tl_api.active_npc("Lottie")
        time.sleep(1)
        tl_api.clear_animation("f")
        time.sleep(1)

    if n == 4:
        point = [
            [-855748.0, 576394.8125, -48654.69921875],
            [-855361.25, 576064.125, -48304.20703125],
            [-855281.0, 575076.5, -47874.58984375],
            [-855777.9375, 574217.8125, -47802.734375]
        ]
        if tl_api.point_distance(*point[3],n=3) > 200:
            p_list = tl_api.format_point(point)
            a = tl_api.get_nearest_point(p_list)
            for k in range(a, len(point)):
                if not tl_api.move_position(*point[k]): return
            time.sleep(1)
            return

        time.sleep(0.2)
        tl_api.active_npc("Resistance Soldier")
        time.sleep(5)

    if n == 5:
        def Whisperion():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Whisperion":
                return True
            return False

        p_list = [
            [-856484, 570847, -48264],
            [-853108, 567237, -47950],
            [-853251.8125, 567420.75, -47975.91796875],
        ]
        p_list = tl_api.format_point(p_list)
        a = tl_api.get_nearest_point(p_list)
        for k in range(a, len(p_list)):
            tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z)

        # tl_api.move_position(-853251.8125, 567420.75, -47975.91796875)
        tl_api.active_npc("Great Tree Whisperion")
        tl_api.clear_animation("esc")
