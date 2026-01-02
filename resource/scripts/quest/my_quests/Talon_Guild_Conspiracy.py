import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    def search_UI_list(lists):
        for k in range(len(lists)):
            if tl_api.find_text(lists[k]):
                return k

    def move(x, y, z):
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, x, y, z) > 200:
            if not tl_api.path_move_position(x, y, z): return
            time.sleep(0.1)
        return True

    def to_task():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Akidu Valley":
            tl_api.teleport("Akidu Valley")
            return
        if not move(-52145.046875,499993.4375,-35366.71484375): return
        tl_api.active_npc("Orc Building")
        time.sleep(0.1)
        tl_api.clear_chat(5)
        tl_api.clear_animation("f")

    def attack_target(target, skill=None):
        # 获取技能名称
        def get_skill():
            skill = tl_api.af_api.api_GetQuickSlots()
            skill_names = []
            for q in skill:
                if q.m_Name:
                    skill_names.append(q.m_Name)
                    if len(skill_names) >= 12:
                        break
                else:
                    break
            return skill_names

        if skill is None:
            skill = get_skill()

        # 判断是否停止移动
        def end_move():
            list = tl_api.get_sorted_list(target)
            if list:
                if tl_api.target_distance(list[0]) <= 2:
                    return True
            return False

        # 判断攻击目标一致
        def target_info(my_target):
            list = tl_api.get_sorted_list(my_target.m_utf8name)
            if list:
                for k, v in enumerate(list):
                    if v.m_id == my_target.m_id:
                        return v.m_AttackSkillName_utf8, v.m_AttackSkillChargeRemainingTime
            return None, None

        print(f"开 始 攻 击: {target}")
        a = 0

        target_list = tl_api.get_sorted_list(target)
        print(f'attack : {target}')
        # 移动到目标附近
        if tl_api.target_distance(target_list[0]) > 2:
            tl_api.path_move_position(target_list[0].m_x, target_list[0].m_y, target_list[0].m_z, end_move)
        end_time = time.time() + 150
        while True:
            # 人物死亡
            if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                return True
            # 目标不存在， 退出攻击
            if tl_api.is_target_death(target_list[0]):
                return True
            # 攻击中处于变身状态， 退出攻击
            if tl_api.is_animal_morphology():
                return True
            tl_api.af_api.api_FacingCoordinates(target_list[0].m_x, target_list[0].m_y, target_list[0].m_z)
            tl_api.af_api.api_SelectObject(target_list[0].m_id)
            # 每隔200毫秒判断释放技能
            if a % 2 == 0:
                tl_api.use_skill()
            time.sleep(0.1)

            ms = tl_api.get_sorted_list("Arthur Talon")
            if ms:
                tl_api.attack_target(ms[0])
                break
            a += 1
            current_time = time.time()  # 获取当前时间
            if current_time >= end_time:  # 检查是否达到结束时间
                print("已达到固定时间，退出循环。")
                break  # 跳出循环

    UI_list = [
        "Speak with Zarek",
        "Defeat the traitor collaborating with",  # 0
    ]
    index_ui = tl_api.serach_ui(UI_list)
    print(index_ui)
    if index_ui == None:
        to_task()

    if index_ui == 0:
        if not move(-64559.8515625, 487876.46875, -51147.1171875): return
        time.sleep(0.2)
        tl_api.active_npc("Zarek")
        time.sleep(0.2)
        tl_api.clear_animation("f")

    if index_ui == 1:
        if not move(-64660.83203125,487912.03125,-51148.33984375): return
        attack_target("Zarek")
        time.sleep(0.2)
