# -*- coding: utf-8 -*-
from tlapi import TLApi
import time


def execute_tasks(quest_number, tl_api: TLApi):
    # 是否需要重新进入副本地图
    def join_dungeon():
        if not tl_api.in_dungeon():
        # if tl_api.find_text("Go to Jacque Hander's Office in Stonegard Castle to continue the adventure") or tl_api.find_text("Go to the Library in Purelight Tower 1F to continue the adventure"):
            # 不在地图传送
            if not ("Purelight Tower" in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8):
                tl_api.teleport("Purelight Tower")
                return False
            
            # 如果在剧情中
            if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                tl_api.clear_animation("f")
                return False
            
            # 不在剧情中交互
            if tl_api.point_distance(-357830.8125, 457842.1875, -41440.484375) > 200:
                tl_api.path_move_position(-357830.8125, 457842.1875, -41440.484375)
                return False
            tl_api.active_npc("Purelight Tower Library")
            tl_api.clear_chat(1)
            time.sleep(1)
            return False
        
        return True
    
    # 使用钩锁
    def use_grap_ring(ring_name, rin_number):
        x, y, z = 0, 0, 0
        ring_list=tl_api.get_sorted_list(ring_name)
        if tl_api.af_api.api_GetLocalPlayer():
            x, y, z = tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z
        one_time = time.time() 
        while True:
            # if tl_api.is_game_disconnected():
            #     return
            if time.time() - one_time > 20:
                print("钩锁超时")
                return
            if tl_api.af_api.api_GetLocalPlayer():
                if x != tl_api.af_api.api_GetLocalPlayer().m_x and y != tl_api.af_api.api_GetLocalPlayer().m_y and z != tl_api.af_api.api_GetLocalPlayer().m_z:
                    return
                else:
                    tl_api.af_api.api_FacingCoordinates(ring_list[rin_number].m_x, ring_list[rin_number].m_y, ring_list[rin_number].m_z)
                    time.sleep(0.2)
                    tl_api.af_api.api_SelectObject(ring_list[rin_number].m_id)
                    time.sleep(0.2)
                    tl_api.click_keyboard("f")
                    # tl_api.interactive_by_id(ring_list[rin_number].m_id)
            else:
                time.sleep(0.5)

    # ui是否超时
    def ui_time_timeout(ui):
            for i in range(0,15):
                time.sleep(1)
                if tl_api.find_text(ui):
                    return True
            return False

    # 是否在副本
    if not join_dungeon():
        return
    
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")

    if quest_number == 1:
        UI_list = [
            "Defeat the Arkeum Legion with your ally", #0
            "Move to Temple 2 with your ally", #1
            "Incapacitate the Invincible Gallu and deactivate the pillar", #2
            "Remove the Magic affecting the Soul Stones", #3
            "Defeat the Gallu Soldier inside the barrier", #4
            "Infuse Mana of the Star Fragment to your ally", #5
            "Speak with your ally", #6
            "Speak to Henry", #7
            "Inject the barrier with mana and move outside the temple", #8
            "Move to Temple 1 to avoid Berge", #9
            "Infuse Mana of the Star Fragment to Henson and allies", #10
            "Speak with Henson", #11
            "Move to the Light Sanctum Ruins", #12
            "Speak with Clay at the Shattered Temple Light Sanctum Ruins" #13
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        
        # print(tl_api.get_point_distance(tl_api.get_sorted_list("Sophia")[0].m_x, tl_api.get_sorted_list("Sophia")[0].m_y, tl_api.get_sorted_list("Sophia")[0].m_z, -317164.65625, 484956.59375, -50572.91796875))
        if tl_api.get_sorted_list("Sophia") and tl_api.get_point_distance(tl_api.get_sorted_list("Sophia")[0].m_x, tl_api.get_sorted_list("Sophia")[0].m_y, tl_api.get_sorted_list("Sophia")[0].m_z, -317164.65625, 484956.59375, -50572.91796875) < 500:
            if index_ui == 0:
                if tl_api.path_move_position(-317164.65625, 484956.59375, -50572.91796875) == False: return
                objects = tl_api.get_sorted_list(["Invincible Gallu Soldier", "Arkeum Shadowmancer"])
                if objects:
                    for obj in objects:
                        if tl_api.target_distance(obj) <= 10 and obj.m_hp != 1:
                        # if obj.m_utf8name in ("Invincible Gallu Soldier", "Arkeum Shadowmancer"):
                            tl_api.attack_target(obj)
                            return
                
                # 卡攻击UI加强判断
                npc=tl_api.get_sorted_list("Pillar of Immorality")
                if not npc:
                    print("道具法杖不存在")
                    tl_api.teleport("Purelight Tower")
                    return
                if tl_api.target_distance(npc[0]) <= 15:
                    if tl_api.path_move_position(-316595.28125, 484525.75, -50537.5) == False: return
                    tl_api.active_npc("Pillar of Immorality")
                    if not ui_time_timeout("Move to Temple 2 with your ally"):
                        # 如果超过15秒，跟随ui还没出来传送出去
                        tl_api.teleport("Purelight Tower")
                        time.sleep(1)
                    return
                
                

            # 交互法杖UI
            if tl_api.find_text("Incapacitate the Invincible Gallu and deactivate the pillar"):
                if tl_api.path_move_position(-316595.28125, 484525.75, -50537.5) == False: return
                tl_api.active_npc("Pillar of Immorality")
                tl_api.wait_for_active()
                
                
        if  index_ui == 1:
            if tl_api.get_sorted_list("Sophia") and tl_api.get_point_distance(tl_api.get_sorted_list("Sophia")[0].m_x, tl_api.get_sorted_list("Sophia")[0].m_y, tl_api.get_sorted_list("Sophia")[0].m_z, -313467.34375, 487332.84375, -50564.14453125) > 800:
                def dis1():
                    target = tl_api.get_sorted_list("Sophia")
                    if target and tl_api.target_distance(target[0]) < 2:
                        return True
                    return False
                if tl_api.path_move_position_a(tl_api.get_sorted_list("Sophia")[0].m_x, tl_api.get_sorted_list("Sophia")[0].m_y, tl_api.get_sorted_list("Sophia")[0].m_z, dis1) == False: return
                
                objects = tl_api.get_sorted_list(10)
                if objects:
                    for obj in objects:
                        if obj.m_utf8name in ("Invincible Gallu Soldier", "Arkeum Shadowmancer"):
                            tl_api.attack_target(obj)
                    return
                
                # 卡跟随UI加强判断
                npc=tl_api.get_sorted_list("Pillar of Immorality")
                if tl_api.target_distance(npc[0]) <= 15:
                    if tl_api.path_move_position(-316595.28125, 484525.75, -50537.5) == False: return
                    tl_api.active_npc("Pillar of Immorality")
                    time.sleep(6)
                    return
                return
            if tl_api.path_move_position(-313467.34375, 487332.84375, -50564.14453125) == False: return
            objects = tl_api.get_sorted_list(20)
            if objects:
                for obj in objects:
                    if obj.m_utf8name in ("Arkeum Soldier", "Invincible Gallu Archer"):
                        tl_api.attack_target(obj)
                        return
            if tl_api.path_move_position(-310753.8125, 487694.625, -50561.46484375) == False: return
            objects = tl_api.get_sorted_list(10)
            if objects:
                for obj in objects:
                    if obj.m_utf8name in ("Arkeum Soldier", "Invincible Gallu Archer","Invincible Gallu Knight"):
                        tl_api.attack_target(obj)
        # print(tl_api.get_point_distance(tl_api.get_sorted_list("Sophia")[0].m_x, tl_api.get_sorted_list("Sophia")[0].m_y, tl_api.get_sorted_list("Sophia")[0].m_z, -308510.0625, 485329.21875, -50462.8515625))
        if index_ui == 0 and not tl_api.get_sorted_list("Sophia"):
            def dis_npc():
                if tl_api.get_sorted_list("Sophia"):
                    return True
                return False
            if tl_api.path_move_position(-308510.0625, 485329.21875, -50462.8515625, dis_npc) == False: return
        if tl_api.get_sorted_list("Sophia") and tl_api.get_point_distance(tl_api.get_sorted_list("Sophia")[0].m_x, tl_api.get_sorted_list("Sophia")[0].m_y, tl_api.get_sorted_list("Sophia")[0].m_z, -308510.0625, 485329.21875, -50462.8515625) < 1500:
            if index_ui == 0:
                if tl_api.path_move_position(-308510.0625, 485329.21875, -50462.8515625) == False: return
                objects = tl_api.get_sorted_list(20)
                if objects:
                    for obj in objects:
                        if obj.m_utf8name in ("Invincible Gallu Archer", "Arkeum Shadowmancer", "Invincible Gallu Knight"):
                            tl_api.attack_target(obj)
            if tl_api.find_text("Incapacitate the Invincible Gallu and deactivate the pillar"):
                if tl_api.path_move_position(-308510.0625, 485329.21875, -50462.8515625) == False: return
                objects = tl_api.get_sorted_list(20)
                if objects:
                    for obj in objects:
                        if obj.m_utf8name in ("Invincible Gallu Archer", "Arkeum Shadowmancer", "Invincible Gallu Knight"):
                            tl_api.attack_target(obj)
                tl_api.active_npc("Pillar of Immorality")
                tl_api.wait_for_active()
        if index_ui == 3:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.path_move_position(-307222.53125, 486181.625, -50462.8515625) == False: return
                tl_api.active_npc("Silent Spider Soul Stone")
                time.sleep(2)
            tl_api.clear_animation("esc")
        if index_ui == 4:
            objects = tl_api.get_sorted_list("Gallu Soldier")
            if objects:
                for obj in objects:
                    if tl_api.target_distance(obj) < 10:
                        tl_api.attack_target(obj)
        if index_ui == 5:
            if tl_api.path_move_position(-308090.25, 485507.46875, -50462.8515625) == False: return
            tl_api.active_npc("Sophia")
            tl_api.clear_chat(2)
        if index_ui == 6 or index_ui == 7: #  旧ui Speak to Henry
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.path_move_position(-308090.25, 485507.46875, -50462.8515625) == False: return
                tl_api.active_npc("Sophia")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
        if index_ui == 8:
            if tl_api.path_move_position(-309085.53125, 482351.75, -50271.2421875) == False: return
            tl_api.active_npc("Rift of the Barrier")
            tl_api.clear_chat(2)
            time.sleep(1)
        if index_ui == 9:
            point = [
                (-311479.3125, 486337.5, -50375.3515625),
                (-315573.1875, 484463.84375, -50431.6484375),
                (-316464.8125, 483415.46875, -50604.453125),
                (-317861.3125, 482079.6875, -50911.48046875),
                # (-319054.5625, 480831.65625, -49919.328125),
                (-319128.96875, 480758.1875, -49838.1796875),
                (-325786.1875, 475709.21875, -50602.89453125)
            ]
            point1 = [
                (-321080, 478097.125, -50772.2421875),
            ]
            def effect():
                if tl_api.check_player_effect("Effect_Codex_Surveilance_Petrification_DND"):
                    return True
                return False

            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                a = tl_api.format_point(point)
                index = tl_api.get_nearest_point(a)

                for k in range(index, len(a)):
                    if effect():
                        break
                    if k == 0:
                        if not tl_api.path_move_position(a[k].x, a[k].y, a[k].z, effect):
                            return
                    else:
                        if not tl_api.is_animal_morphology() and k == 1:
                            tl_api.click_keyboard("shift")
                        if tl_api.move_position(a[k].x, a[k].y, a[k].z, effect) == False: return
                    if k == 3:
                        use_grap_ring("Grappling Ring", 0)
                        time.sleep(1)
                    if k == 4:
                        tl_api.fly_moving(point1)
                tl_api.active_npc("Rift of the Barrier")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
        if index_ui == 10:# Infuse Mana of the Star Fragment to Henson and allies
            point = [
                (-326050.40625, 473676.09375, -50578.3828125, "Robert"),
                (-325793.96875, 473989.21875, -50603.03125, "Henson"),
                (-325610.28125, 473549.1875, -50591.390625, "Rutaine")
            ]
            for k in point:
                if tl_api.path_move_position(k[0], k[1], k[2]) == False : return
                tl_api.active_npc(k[3])
                tl_api.clear_chat(2)
        if index_ui == 11:
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.path_move_position(-325793.96875, 473989.21875, -50603.03125) == False: return
                tl_api.active_npc("Henson")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")
            time.sleep(4)
        if index_ui == 12 or index_ui == 13:
            point = [
                (-319965.625, 476954.96875, -51003.33984375),
                (-319347.75, 476754.4375, -50958.3984375),
                (-318954.25, 476578.46875, -50915.4453125),
                (-317796.1875, 476607.5625, -50035.35546875),
                (-316809.59375, 476775.8125, -49617.83984375),
                (-309280.09375, 472618.6875, -50792.60546875)
            ]
            point1 = [
                (-312318.6875, 475311.78125, -50950.31640625)
            ]
            target = tl_api.get_sorted_list("Clay")
            if len(target) <= 0 or tl_api.target_distance(target[0]) >20:
                a = tl_api.format_point(point)
                index = tl_api.get_nearest_point(a)

                for k in range(index, len(a)):
                    if k == 1:
                        tl_api.af_api.api_FacingCoordinates(a[k].x, a[k].y, a[k].z)
                        time.sleep(1)
                        tl_api.click_keyboard("w", 1)
                        time.sleep(0.5)
                        tl_api.click_keyboard("space")
                        tl_api.click_keyboard("w", 2)
                    if k == 0:
                        if not tl_api.path_move_position(a[k].x, a[k].y, a[k].z):
                            return
                    else:
                        if tl_api.move_position(a[k].x, a[k].y, a[k].z) == False: return
                    if k == 2:
                        tl_api.use_grap_ring("Grappling Ring", 0)
                        time.sleep(1)
                    if k == 4:
                        tl_api.fly_moving(point1)
                return
            else:
                if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    objects = tl_api.get_active_list()
                    if objects:
                        for obj in objects:
                            tl_api.attack_target(obj)
                    target = tl_api.get_sorted_list("Clay")
                    if tl_api.target_distance(target[0]) > 10:
                        if tl_api.path_move_position(-309280.09375, 472618.6875, -50792.60546875) == False: return
                    tl_api.active_npc("Clay")
                    tl_api.clear_chat(2)
                    time.sleep(1)
                tl_api.clear_animation("f")
    
    
    if quest_number == 2:
        UI_list = [
            "Approach the portal and follow Berge",
            "Defeat the Arkeum Legion with Clay",
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)


        # 移动去最后一个打怪点
        def move_to_final_monster():
            point = [
                (-309280.09375, 472618.6875, -50792.60546875),
                (-302507.78125, 471113.40625, -48798.8515625), # 石桥前点
                (-302121.96875, 470786.875, -48538.58984375), # 石桥上
                (-300702.3125, 469267.9375, -48072.8515625), # 石桥后点
                (-299116.90625, 462699.375, -48067.8515625),  # Arkeum Arbiter , Invincible Gallu Knight,Arkeum Shadowmancer,Invincible Gallu Archer
            ]
            a = tl_api.format_point(point)
            index = tl_api.get_nearest_point(a)
            for k in range(index, len(a)):
                print(f"移 动 去 路 径 点 {k} . . .")
                if k < 2:
                    if tl_api.path_move_position(*point[k]) == False: return
                else:
                    if tl_api.move_position(*point[k]) == False: return

                if k in (1, 3):
                    time.sleep(5)
                    if k == 1:
                        tl_api.clear_animation("f")

        if index_ui == 0:
            time.sleep(7)
            move_to_final_monster()
            point_circle = [-295964.09375, 458919.625, -48070] # 交互黑洞点
            objects = tl_api.get_sorted_list("Clay")
            if objects:
                    print(tl_api.get_point_distance(objects[0].m_x, objects[0].m_y, objects[0].m_z, *point_circle, n=1))
                    if tl_api.get_point_distance(objects[0].m_x, objects[0].m_y,objects[0].m_z, *point_circle, n=1) < 1000:
                        tl_api.af_api.api_FacingCoordinates(*point_circle)
                        print("按 键 W 移 动")
                        time.sleep(1)
                        tl_api.click_keyboard("w", 1)
                        time.sleep(8)
                        tl_api.click_keyboard("w", 2)
                        return
                    else:
                        tl_api.af_api.api_FacingCoordinates(objects[0].m_x, objects[0].m_y, objects[0].m_z)
                        tl_api.click_keyboard("w", 1)
                        time.sleep(0.5)
                        tl_api.click_keyboard("w", 2)
            else:
                print("格莱不存在")
            

        if index_ui == 1:
            npc_names = [
                "Arkeum Shadowmancer",
                "Arkeum Arbiter",
                "Invincible Gallu Knight",
                "Invincible Gallu Archer"
            ]
            move_to_final_monster()
            if tl_api.point_distance(-299014.75, 462380.84375, -48067.8515625) > 200:
                print("移 动 去 打 怪 目 标 点")
                if tl_api.path_move_position(-299014.75, 462380.84375, -48067.8515625) == False: return
            for npc in npc_names:
                objects = tl_api.get_sorted_list(npc)
                if objects:
                    for obj in objects:
                        if tl_api.target_distance(obj) < 15:
                            tl_api.attack_target(obj)
        if tl_api.find_text("Incapacitate the Invincible Gallu and deactivate the pillar"):
            tl_api.path_move_position(-298797.09375, 461848.3125, -48067.8515625)
            tl_api.active_npc("Pillar of Immorality")
            tl_api.wait_for_active()
