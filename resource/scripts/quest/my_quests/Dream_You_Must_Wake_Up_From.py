import math
import time

from tlapi import TLApi

skill = ["Decisive Sniping", "Ensnaring Arrow", "Zephyr's Nock"]

def execute_tasks(n, tl_api: TLApi):
    def in_story():
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            return True

    def attack():
        m_list = tl_api.get_sorted_list("Wraith Arbiter", distance=10)
        if m_list:
            tl_api.attack_target(m_list[0])
            print(" 怪 物 死 亡 . . ")
            return False
        print(" 没 有 找 到 怪 物 . .")
        return True

    def normal_attack():
        print(" 普 通 攻 击 . . ")
        m_list = tl_api.get_sorted_list("Wraith Archer", distance=20)
        if not m_list:
            print(" 没 有 找 到 怪 物 . .")
            return True
        if m_list:
            tl_api.af_api.api_FacingCoordinates(m_list[0].m_x, m_list[0].m_y, m_list[0].m_z)
            tl_api.af_api.api_SelectObject(m_list[0].m_id)
            end_time = time.time() + 15
            while True:
                if tl_api.is_game_disconnected():
                    return
                tl_api.change_weaponindex(1)
      
                tl_api.click_keyboard('e')
                if is_kill(m_list[0]):
                    print(" 怪 物 死 亡 . . ")
                    return True
                time.sleep(0.5)

                current_time = time.time()  # 获取当前时间
                if current_time >= end_time:  # 检查是否达到结束时间
                    print("已达到固定时间，退出循环。")
                    return False
        

    def is_kill(Monster):
        monster_list = tl_api.get_sorted_list(Monster.m_utf8name)
        if monster_list is None:
            return True
        for v in monster_list:
            if v.m_id == Monster.m_id and tl_api.target_distance(v) <= 16:
                return False
        return True

    # 快速移动
    def change_move():
        tl_api.click_keyboard("w", 1)
        time.sleep(0.5)
        tl_api.click_keyboard("shift")
        time.sleep(1.5)
        tl_api.click_keyboard("w", 2)

    # 快速移动A
    def change_moveA(number):
        tl_api.click_keyboard("shift")
        time.sleep(0.2)
        tl_api.click_keyboard("w", 1)
        for k in range(int(number/0.1)):
            # if tl_api.find_text("Currently unable to morph into a Morphed"):
            #     print(" 卡 变 身 重 启")
            #     tl_api.kill_game()
            #     return
            time.sleep(0.1)
        tl_api.click_keyboard("w", 2)

    if n == 1:
        print('执行任务1')
        p_list = [
            [-856133.625, 630478.1875, -51116.60546875],  # 0 第一个怪物点
            [-857113.1875, 634119.125, -51038.87109375],  # 1 第一个封路点
            [-861010, 635737.1875, -51054.1015625],  # 2 第二个怪物点 判断防御教程
            [-865364.875, 637170.125, -50862.73046875],  # 3 转弯点
            [-864989.9375, 640494.6875, -50447.1796875],  # 4 第4个怪物点 弓箭手
            [-865006.875, 641497.875, -50484.25390625],  # 5 准备变狼
            [-863850.5625, 643928.5625, -50613.84375],  # 6 变狼
        ]
        p_list = tl_api.format_point(p_list)
        a = tl_api.get_nearest_point(p_list)
        for k in range(a, len(p_list)):
            print(f"路径点 {k}")
            if k == 6:
                time.sleep(3)

            tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z, in_story)

            # 剧情中处理
            if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                tl_api.click_keyboard("esc")
                time.sleep(0.1)
            # 防御UI判断
            if tl_api.find_png("other\\defensive skill.bmp"):
            # if tl_api.find_text("to use Defensive Skill"):
                tl_api.click_keyboard("q")
                time.sleep(3)
                return
            # 快速移动
            if tl_api.find_png("other\\toDash.bmp"):
            # if tl_api.find_text('to dash'):
                change_move()
                tl_api.click_keyboard("shift")
                return

            if k >= 4:
                if not normal_attack(): return
            elif not attack(): return
                

    if n == 2:
        print('执行任务2')
        p_list = [
            [-863850.5625, 643928.5625, -50614.09375],  # 切换点222222
            [-862926.5625, 645113.625, -50543.4765625],
            [-862726.75, 646314.9375, -50462.95703125],
            [-862688.1875, 647729.9375, -50404.109375],  # 门洞之前
            [-862485, 648341, -50402],  # 门洞之后
            [-862257, 649054, -51075],  # 落下点
        ]
        p_list = tl_api.format_point(p_list)
        a = tl_api.get_nearest_point(p_list)
        for k in range(a, len(p_list)):
            print(f"路径点 {k}")
            tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z, in_story)
            if in_story():
                tl_api.click_keyboard("esc")
                if tl_api.find_png("other\\toDash.bmp"):
                # if tl_api.find_text('to dash'):
                    change_move()
                return

            if k == 3:
                tl_api.af_api.api_FacingCoordinates(p_list[k+1].x, p_list[k+1].y, p_list[k+1].z)
                change_moveA(1.5)
                return

    if n == 3:
        def wait(number):
            for i in range(math.floor(number / 200)):
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Resistance Depot":
                    return
                if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    return
                time.sleep(0.2)

        p_list = [
            [-862146, 649642, -51089],    # 门洞之前
            [-861757.8125, 650660.5, -51148.06640625],  # 门洞之后
            [-861238, 651858, -51141],
            [-861040.375, 652339.125, -51140.78515625],
            [-861056, 652697, -51141]      # 怪物点
        ]
        p_list = tl_api.format_point(p_list)
        a = tl_api.get_nearest_point(p_list)
        for k in range(a, len(p_list)):
            tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z, in_story)
            if k == 0:
                tl_api.af_api.api_FacingCoordinates(p_list[k+1].x, p_list[k+1].y, p_list[k+1].z)
                change_moveA(1.5)
                return

        li1 = tl_api.get_sorted_list("Wraith Wizard")
        if not li1:
            tl_api.clear_animation("esc")
            wait(2000)
        if li1:
            tl_api.attack_target(li1[0])
            tl_api.clear_animation("f")
