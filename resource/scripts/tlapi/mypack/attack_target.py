import time
# from tlapi import TLApi
#  攻击普通目标 --- 胡健
def attack_target_loop(self, target, health, remove):
    # 怪物默认目标ID
    current_id = 4294967295

    delay_skill = [
        "Skill_MazeImmortalGuardianBerserker_TripleHit",
    ]

    # 跳跃技能表
    jump_skill = [
        "Skill_CCG10_ImmortalGuardianBerserker_SelfJump",
    ]

    #判断是否停止移动
    def end_move():
        if self.af_api.api_GetLocalPlayer().m_isAnimation:
            print("攻 击 移 动 剧 情 跳 出")
            return True
        list = self.get_sort_list_id(target.m_id)
        if not list:
            return False
        # list = self.get_sorted_list(target.m_utf8name)
        if list and self.target_distance(list[0]) <= 3:
            print(f"目标距离: {self.target_distance(list[0])}, 目标ID: {list[0].m_id}, 指定id: {target.m_id}")
            return True
    
    # 判断攻击目标技能
    # my_target
    def target_skill():
        list = self.get_active_list()
        if not list:
            return False
        for k, v in enumerate(list):
            # if (v.m_AttackSkillName_utf8 in defeat_skill or v.m_AttackSkillName_utf8 in jump_skill or v.m_AttackSkillName_utf8 in delay_skill) and v.m_AttackSkillChargeRemainingTime <= 0.5:
            if v.m_AttackSkillName_utf8 in (self.defeatskill+jump_skill+delay_skill) and v.m_AttackSkillChargeRemainingTime <= 0.5:
                print(v.m_AttackSkillName_utf8)
                return True
        return False
    
    # 技能反击
    def player_defeat():
        last = time.time()
        while True:
            if time.time() - last >= 6:
                return True
            list = self.get_active_list()
            if not list:
                return True
            for k, v in enumerate(list):
                if v.m_AttackSkillName_utf8 in self.defeatskill and v.m_AttackSkillChargeRemainingTime < 0.8 and self.af_api.api_GetLocalPlayer().m_stamina > 35:
                    print("\n 防 守 反 击 . . . . .\n")
                    self.click_keyboard('q')
                    time.sleep(0.5)
                    return True
                elif v.m_AttackSkillName_utf8 in delay_skill and v.m_AttackSkillChargeRemainingTime <= 0.5 and self.af_api.api_GetLocalPlayer().m_stamina > 35:
                    print("\n 延 迟 防 守 反 击 . . . . .\n")
                    time.sleep(1.2)
                    self.click_keyboard('q')
                    time.sleep(0.1)
                    return True
                elif v.m_AttackSkillName_utf8 in jump_skill and v.m_AttackSkillChargeRemainingTime <= 0.55:
                    print("\n 跳 跃 . . . . .\n")
                    self.click_keyboard('space', click_n=3)
                    # time.sleep(0.1)
                    return True
            return False


    # 切换为动作模式
    self.change_game_mode("Action Mode enabled.")

    # 搜索目标
    target_list = self.get_sort_list_id(target.m_id)
    if not target_list:
        return False
    
    # 判断怪物归属， 无归属直接退出
    if remove and target_list[0].m_hateTarget != self.af_api.api_GetLocalPlayer().m_id and target_list[0].m_hateTarget != current_id:
        print("跳怪111")
        return True
    
    # 移动到目标附近
    if self.target_distance(target_list[0]) > 3:
        print(f"移动去: {target_list[0].m_utf8name}, 距离: {self.target_distance(target_list[0])}")
        if target_list[0].m_utf8name != "King Verte":
            self.path_move_position(target_list[0].m_x, target_list[0].m_y, target_list[0].m_z, end_move)

    # if not target_list[0].m_target_invalid and self.target_distance(target_list[0]) <= 3:
    #     self.errorTarget.append(target_list[0].m_id)
    #     return False
    
    a = 0
    current_time = time.time()
    current_hp = target_list[0].m_hp

    print(f"攻 击 目 标 : {target_list[0].m_utf8name}")
    
    self.change_weaponindex(0)
    while True:
        if self.af_api.api_GetLocalPlayer().m_isAnimation or self.af_api.api_GetLocalPlayer().m_hp ==0:
            return False
        
        # # 设置攻击移动
        # if self.find_text("You are too far away from the target."):
        #     if not self.check_NCStorageLocalData():
        #         self.kill_game()
        #         return False
        
        # 目标不存在， 退出攻击
        if self.is_target_death(target_list[0]):
            self.click_keyboard('x', click_n=2)
            return True
        
        # 攻击中处于变身状态， 退出攻击
        if self.is_animal_morphology():
            self.click_keyboard("shift")
            time.sleep(0.5)
            continue
            # return True
        
        # 根据ID实时查询目标信息
        selected_target = self.get_sort_list_id(target_list[0].m_id)
        if not selected_target:
            print("目标不存在， 退出攻击")
            self.click_keyboard('x', click_n=2)
            return True
        
        # # 判断怪物归属， 无归属直接退出
        # if remove and selected_target[0].m_hateTarget != self.af_api.api_GetLocalPlayer().m_id and selected_target[0].m_hateTarget != current_id:
        #     print("跳怪")
        #     return True
        
        # # 超过距离移动
        # if self.target_distance(selected_target[0] > 2:
        #     self.path_move_position(selected_target[0].m_x, selected_target[0].m_y, selected_target[0].m_z, end_move)         
        
        # 面向选择目标
        self.af_api.api_FacingCoordinates(selected_target[0].m_x, selected_target[0].m_y, self.af_api.api_GetLocalPlayer().m_z)
        self.af_api.api_SelectObject(target_list[0].m_id)
        
        # 判断目标残血后，是否退出
        if health and (selected_target[0].m_hp / selected_target[0].m_hpMax) <= health:
            self.click_keyboard('x', click_n=2)
            print("指定残血退出攻击")
            return True
            
        # 判断跳跃反击
        if target_skill() and self.af_api.api_GetLocalPlayer().m_stamina > 35:
            player_defeat()
 
        # 每隔300毫秒判断释放技能
        if a % 3 == 0:
            print(f"HP: {selected_target[0].m_hp} / {current_hp}")
            self.use_skill()
        time.sleep(0.1)
        a += 1

        # 20 秒怪无伤 认定打怪失败卡点
        if time.time() - current_time > 20:
            print("判断怪物状态")
            if selected_target[0].m_hp == current_hp:
                self.click_keyboard('x', click_n=2)
                print("移 动 随 机 点 . ")
                self.move_random_point()
                if self.af_api.api_GetLocalPlayer().m_level > 4:
                    print(f'20 秒 怪 无 伤, 攻 击 失 败 . .')
                    self.click_keyboard('w', 1)
                    time.sleep(0.5)
                    self.click_keyboard('w')
                    time.sleep(0.5)
                    self.teleport("B")
                    time.sleep(1)
                self.click_keyboard('w')
                time.sleep(0.5)
                return False
            else:
                print("更新时间统计")
                current_time = time.time()
                current_hp = selected_target[0].m_hp
