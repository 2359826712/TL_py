# -*- coding: utf-8 -*-
from tlapi import TLApi
import time


def execute_tasks(quest_number, tl_api: TLApi):
    def attack_target(target):
        monster_skill = [
            "Skill_AntiKingArmyNightMare_DarkCircle",
            # "Skill_AntiKingArmyNightMare_BlinkShield",
            "Skill_AntiKingArmyNightMare_PieceofStar_B_5"
        ]

        # 判断是否停止移动
        def end_move():
            list = tl_api.get_sorted_list(target)
            if list and tl_api.target_distance(list[0]) <= 2:
                return True
            return False

        def get_sorted_list():
            my_list = []
            if tl_api.af_api.api_getRangeActors():
                for k in tl_api.af_api.api_getRangeActors():
                    if not k.m_utf8name and k.m_id > 0:
                        dis = tl_api.point_distance(-865204.625, 636510, -50900.6015625, k.m_x, k.m_y, k.m_z)
                        if 500 < dis < 2000:
                            my_list.append(k)
            sorted_list = sorted(my_list, key=lambda x: tl_api.target_distance(x))
            return sorted_list

        def clay_skill():
            object1 = tl_api.get_sorted_list("Clay")
            if object1:
                for obj in object1:

                    if obj.m_AttackSkillName_utf8 == "Skill_NamedClay09_DestroyShield":
                        print(obj.m_AttackSkillName_utf8)
                        return True
                return False

        def npc_skill():
            object1 = tl_api.get_sorted_list("Berge")
            if object1:
                for obj1 in object1:
                    if obj1.m_Effects:
                        for b in obj1.m_Effects:
                            if b.name_utf8 == "Effect_Nightmare_Barrier_damageShield":
                                time.sleep(2)
                                list1 = get_sorted_list()
                                for p in list1:
                                    tl_api.click_keyboard("x")
                                    tl_api.click_keyboard("x")
                                    tl_api.click_keyboard("x")
                                    tl_api.move_position(p.m_x, p.m_y, p.m_z)
                                    object1 = tl_api.get_sorted_list("Berge")
                                    if object1:
                                        for obj2 in object1:
                                            if "Effect_Nightmare_Barrier_damageShield" not in obj2.m_Effects:
                                                break
                                    if clay_skill():
                                        break
        # 判断攻击目标一致
        def target_info(my_target):
            list = tl_api.get_sorted_list(my_target.m_utf8name)
            if list:
                for k, v in enumerate(list):
                    if v.m_id == my_target.m_id:
                        return v.m_AttackSkillName_utf8, v.m_AttackSkillChargeRemainingTime
            return None, None

        # 切换为动作模式
        if tl_api.find_png("Classic_mode.bmp"):
            tl_api.click_keyboard("v")

        print(f"开 始 攻 击: {target}")
        a = 0
        target_list = tl_api.get_sorted_list(target)
        print(f'attack : {target}')
        # 移动到目标附近
        if tl_api.target_distance(target_list[0]) > 2:
            tl_api.path_move_position(target_list[0].m_x, target_list[0].m_y, target_list[0].m_z, end_move)
        while True:
            # if tl_api.is_game_disconnected():
            #     return
            # 人物死亡
            if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                return True
            # 目标不存在， 退出攻击
            if tl_api.is_target_death(target_list[0]):
                return True
            # 攻击中处于变身状态， 退出攻击
            if tl_api.is_animal_morphology():
                tl_api.click_keyboard("shift")
                time.sleep(0.5)
                continue
            tl_api.af_api.api_FacingCoordinates(target_list[0].m_x, target_list[0].m_y, target_list[0].m_z)
            tl_api.af_api.api_SelectObject(target_list[0].m_id)
            # 判断反击条件，缺少人物能量判断
            skill_name, skill_time = target_info(target_list[0])

            if skill_name in monster_skill:
                time.sleep(1.5)
                tl_api.click_keyboard('q')
                time.sleep(0.5)

            npc_skill()

            # 每隔300毫秒判断释放技能
            if a % 3 == 0:
                tl_api.use_skill()
            time.sleep(0.1)
            a += 1

    def is_Disconnected():
        if not tl_api.in_dungeon():
        # if tl_api.find_text(
        #         "Go to Jacque Hander's Office in Stonegard Castle to continue the adventure") or tl_api.find_text(
        #         "Go to the Library in Purelight Tower 1F to continue the adventure"):
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
                    tl_api.teleport("Purelight Tower")
                    return "刷新"
                tl_api.path_move_position(-357830.8125, 457842.1875, -41440.484375)
                tl_api.active_npc("Purelight Tower Library")
                tl_api.clear_chat(1)
                time.sleep(1)
                return "刷新"
            tl_api.clear_animation("f")
            return "刷新"
        return True

    
    
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
    if quest_number != 5 :
        if is_Disconnected() == "刷新": return
        UI_list = [
            "Approach the portal and follow Berge",
            "Advance with Clay"
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if index_ui == 0:
            point = [
                (-309280.09375, 472618.6875, -50792.60546875),
                (-302507.78125, 471113.40625, -48798.8515625),
                (-300702.3125, 469267.9375, -48072.8515625),
                (-299116.90625, 462699.375, -48067.8515625),  # Arkeum Arbiter , Invincible Gallu Knight,Arkeum Shadowmancer,Invincible Gallu Archer
            ]
            a = tl_api.format_point(point)
            index = tl_api.get_nearest_point(a)
            for k in range(index, len(a)):
                if k < 2:
                    if tl_api.path_move_position(a[k].x, a[k].y, a[k].z) == False: return
                else:
                    if tl_api.move_position(a[k].x, a[k].y, a[k].z) == False: return

            time.sleep(7)
            objects = tl_api.get_sorted_list("Clay")
            if objects:
                for obj in objects:
                    print(tl_api.get_point_distance(obj.m_x, obj.m_y, obj.m_z, -295964.09375, 458919.625, -48070))
                    if tl_api.get_point_distance(obj.m_x, obj.m_y, obj.m_z, -295964.09375, 458919.625, -48070) < 1000:
                        tl_api.af_api.api_FacingCoordinates(-295964.09375, 458919.625, -48070)
                        # tl_api.clear_animation("f")
                        time.sleep(1)
                        tl_api.click_keyboard("w", 1)
                        time.sleep(8)
                        tl_api.click_keyboard("w", 2)
                        return
            else:
                print("克莱找不到")
            return
        if index_ui == 1:
            # 技能升级
            skill_list = {
                "DaVinci's Courage" : 9,
                "Nature's Blessing" : 6,
                "Healing Touch" : 6,
                "Valiant Brawl" : 6,
                "Stunning Blow" : 6,
                "Strafing" : 6,
                "Zephyr's Nock" : 6,
                "Death Blow" : 6,
                "Willbreaker" : 6,
                "Gaia Crash" : 6,#Gaia Crash
                "Devastating Smash" : 6,
                "Ensnaring Arrow" : 6,
                "Robust Constitution" : 6,
                "Vital Force" : 6,
                "Cold Warrior" : 6,
                "Victor's Morale" : 6,
                "Devoted Shield" : 6,
                "Earth's Blessing" : 6,
                "Indomitable Armor" : 6,
                "Iron Point Parry" : 6,
            }

            # 强化装备
            def upgrade_equipment():
                png_list = {
                    # '类型': ['图片', '强化等级']
                    "Broadsword of the Resistance": 9,  # 大剑
                    "Visor of the Resistance": 9,  # 头盔
                    "Greaves of the Resistance": 9,  # 裤子
                    "Gauntlets of the Resistance": 9,  # 手套
                    "Sabatons of the Resistance": 8,  # 鞋子
                    "Rutaine's Ring of Wonder": 9,  # 戒指
                }

                tl_api.strengthen_equipment(png_list)

                # if tl_api.find_text("Equipment Enchanting"):
                #     tl_api.click_keyboard("esc")
                #     time.sleep(1)

            # tl_api.skill_update(skill_list)

            # if tl_api.find_text("Skill"):
            #     tl_api.click_keyboard("esc")
            upgrade_equipment()
            # if tl_api.find_text("Equipment Enchanting"):
            #     tl_api.click_keyboard("esc")
            tl_api.add_attribute_points(1)
            tl_api.path_move_position(-864117.0625, 636205, -50904.12890625)
            return
    if quest_number == 2:
        if is_Disconnected() == "刷新": return
        UI_list = [
            "Defeat Berge",
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if index_ui == 0:
            attack_target("Berge")
            time.sleep(2)
            tl_api.clear_animation("f")
            time.sleep(5)

    if quest_number == 3:
        if is_Disconnected() == "刷新": return
        UI_list = [
            "Speak to Destroyed Lunar-0",
            "Speak with Henson"
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if index_ui == 0:
            target = tl_api.get_sorted_list("Lunar-0")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2 and not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                tl_api.path_move_position(-296822.09375, 460092.90625, -48067.8515625, None)
            tl_api.active_npc("Lunar-0")
            tl_api.clear_chat(2)
            time.sleep(1)
            tl_api.clear_animation("f")
        if index_ui == 1:
            target = tl_api.get_sorted_list("Henson")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2 and not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                tl_api.path_move_position(-297378.125, 460603.3125, -48067.8515625, None)
            tl_api.active_npc("Henson")
            tl_api.clear_chat(2)
            time.sleep(1)
            tl_api.clear_animation("f")
    if quest_number == 4:
        if is_Disconnected() == "刷新": return
        UI_list = [
            "Retrieve Clay's Bag",
            "Place your hand on the head of Destroyed Lunar-0"
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if index_ui == 0:
            target = tl_api.get_sorted_list("Clay's Bag")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2 and not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                tl_api.path_move_position(-296822.09375, 460092.90625, -48067.8515625, None)
            tl_api.active_npc("Clay's Bag")
            tl_api.clear_chat(2)
            time.sleep(1)
            tl_api.clear_animation("f")
        if index_ui == 1:
            target = tl_api.get_sorted_list("Lunar-0")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 2 and not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                tl_api.path_move_position(-296822.09375, 460092.90625, -48067.8515625, None)
            tl_api.active_npc("Lunar-0")
            tl_api.clear_chat(2)
            time.sleep(1)
            tl_api.clear_animation("f")

    if quest_number == 5:
        if not tl_api.in_dungeon():
        # if tl_api.find_text("Return to Clay's Office on the Purelight Tower 2F"):
            if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
                tl_api.teleport("Purelight Tower")
                return
            if tl_api.point_distance(-357412.25, 457195.15625, -39848.859375,n=1) > 200:
                tl_api.path_move_position(-357412.25, 457195.15625, -39848.859375)
                return
            tl_api.active_npc("Clay's Office")
            tl_api.clear_chat(1)
            time.sleep(1)
            tl_api.clear_animation("f")
            pass
