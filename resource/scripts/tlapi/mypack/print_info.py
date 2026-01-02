import time
# from tlapi import TLApi
 # 打印信息
def print_info_loop(self, type):
    print("= = = = = = = = = = = = = = = = = =人物信息= = = = = = = = = = = = = = = = = = = ")
    player = self.af_api.api_GetLocalPlayer()
    if player:
        print(f"{player.m_x}, {player.m_y}, {player.m_z}")
        print(f"m_utf8name = {player.m_utf8name} | m_areaName_utf8 = {player.m_areaName_utf8}")
        print(f"m_weaponIndex = {player.m_weaponIndex} | m_stamina = {player.m_stamina}")
        print(f"m_abyssPoint = {player.m_abyssPoint} | m_ContractPoint = {player.m_ContractPoint}")
        print(f"m_isLocal = {player.m_isLocal} | m_obj = {player.m_obj} | m_id = {player.m_id}")
        # print(
        #     f"m_utf8name = {player.m_utf8name} | "
        #     f"m_level = {player.m_level} | "
        #     f"m_areaName_utf8 = {k.m_areaName_utf8} | "
        #     f"m_hp = {player.m_hp} | "
        #     f"m_hpMax = {player.m_hpMax} | "
        #     f"m_mp = {player.m_mp} | "
        #     f"m_mpMax = {player.m_mpMax} | "
        #     f"m_x = {player.m_x} | "
        #     f"m_y = {player.m_y} | "
        #     f"m_z = {player.m_z} | "
        #     f"m_isLocal = {player.m_isLocal} | "
        #     f"m_stamina = {player.m_stamina} | "
        #     f"m_abyssPoint = {player.m_abyssPoint} | "
        #     f"m_PartyDungeonPoint = {player.m_PartyDungeonPoint} | "
        #     f"m_ContractPoint = {player.m_ContractPoint} | "
        #     f"m_weaponIndex = {player.m_weaponIndex} | "
        #     f"m_hateTarget = {player.m_hateTarget} | "
        #     f"m_obj = {player.m_obj} | "
        #     f"m_isMove = {player.m_isMove} | "

        #     f"m_AttackSkillName_utf8 = {player.m_AttackSkillName_utf8} | "
        #     f"m_AttackSkillChargeRemainingTime = {player.m_AttackSkillChargeRemainingTime} | "
        #     f"m_isDaytime = {player.m_isDaytime} | "

        #     )
    else:
        print("人物信息失败")
    if type == 1:
        return
    
    print("= = = = = = = = = = = = = = = = = =周围目标信息= = = = = = = = = = = = = = = = = = = ")
    my_list = self.af_api.api_getRangeActors()
    if my_list:
        sorted_distances = self.sorted_distance(my_list)
        sorted_list = [item for item, distance in sorted_distances]
        a = 0
        for target in sorted_list:
            print(
                f"m_utf8name = {target.m_utf8name} | "
                f"m_isPlayer = {target.m_isPlayer} | "
                f"m_obj = {target.m_obj} | "
                f"m_hateTarget = {target.m_hateTarget} | "
                f"m_level = {target.m_level} | "
                f"m_areaName_utf8 = {target.m_areaName_utf8} | "
                f"m_AttackSkillName_utf8 = {target.m_AttackSkillName_utf8} | "
                f"m_AttackSkillChargeRemainingTime = {target.m_AttackSkillChargeRemainingTime} | "
                f"m_x = {target.m_x} | "
                f"m_y = {target.m_y} | "
                f"m_z = {target.m_z} | "
                f"m_hp = {target.m_hp} | "
                f"m_hpMax = {target.m_hpMax} | "
                f"m_mp = {target.m_mp} | "
                f"m_mpMax = {target.m_mpMax} | "
                f"m_isLocal = {target.m_isLocal} | "
                )
            a += 1
            if a >= 20:
                break 
    else:
        print("周围目标信息失败")
    print("= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =")
    
    
    print("= = = = = = = = = = = = = = = = = =快捷技能信息= = = = = = = = = = = = = = = = = = = ")
    if self.af_api.api_GetQuickSlots():
        for k,skill in enumerate(self.af_api.api_GetQuickSlots()):
            # print(f"m_index: {k} ,-------- {skill.m_Name}")
            if skill.m_Name:
                print(f"m_Name: {skill.m_Name} | "
                    f"m_cooling_time: {skill.m_cooling_time} | "
                    f"m_index: {skill.m_index} | "
                    f"m_bright: {skill.m_bright} | "
                    f"m_CoolingTime: {skill.m_CoolingTime} | "
                    f"m_Resources: {skill.m_Resources} | ")
    else:
        print("快捷技能信息失败")
    print("= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =")

    
    # print("= = = = = = = = = = = = = = = = = =全部技能信息= = = = = = = = = = = = = = = = = = = ")
    # if self.af_api.API_GetAllSkills():
    #     for skill in self.af_api.API_GetAllSkills():
    #         if skill.m_name:
    #             print(f"m_name: {skill.m_name} | "
    #                 f"m_level: {skill.m_level} | "

    #                 f"m_id1: {skill.m_id1} | "
    #                 f"m_id2: {skill.m_id2} | "
    #                 f"m_ResourceCost: {skill.m_ResourceCost} | "
    #                 f"m_IsCooldown: {skill.m_IsCooldown} | "
    #                 )

    # else:
    #     print("全部技能信息失败")
    # print("= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =")
    

    print("= = = = = = = = = = = = = = = = = =背包物品信息= = = = = = = = = = = = = = = = = = = ")
    if self.af_api.api_get_inventory():
        for item in self.af_api.api_get_inventory():
            print(f"m_id: {item.m_id} | "
                f"m_category: {item.m_category} | "
                f"m_count: {item.m_count} | "
                f"m_name: {item.m_name} | "
                f"m_level: {item.m_level} | "
                f"m_colour: {item.m_colour} | "
                f"m_equipment: {item.m_equipment} | "
                )
    else:
        print("背包物品信息失败")
    print("= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =")


    print("= = = = = = = = = = = = = = = = = =传送点信息= = = = = = = = = = = = = = = = = = = ")
    for area, value in self.arealist.items():
        isOpen = self.af_api.api_IsTeleportPointOpen(self.arealist[area][0])
        print(f"area: {area} | "
            f"isOpen: {isOpen}")
    print("= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =") 

    # print("= = = = = = = = = = = = = = = = = =任务信息 0 冒险+探查 = = = = = = = = = = = = = = = = = = = ")
    # if self.af_api.api_GetTasks(0):
    #     for task in self.af_api.api_GetTasks(0):
    #         text = ""
    #         for id, value in enumerate(task.m_ExecutionList):
    #             if text == "":
    #                 text = f"子任务{id}: {value.IsComplete}, 子ID: {value.Id}"
    #             else:
    #                 text = text + " | " + f"子任务{id}: {value.IsComplete}, 子ID: {value.Id}"
    #         print(f"任务名: {task.m_Name}, ID: {task.m_Id} => [" + text + "]")
    # else:
    #     print("冒险+探查任务信息失败")
    # print("= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =")


    # print("= = = = = = = = = = = = = = = = = =任务信息 1 委托 = = = = = = = = = = = = = = = = = = = ")
    # if self.af_api.API_GetTasks(1):
    #     for task in self.af_api.API_GetTasks(1):
    #         text = ""
    #         for id, value in enumerate(task.m_ExecutionList):
    #             if text == "":
    #                 text = f"子任务{id}: {value[0]} - {value[1]} - {value[3]}"
    #             else:
    #                 text = text + " | " + f"子任务{id}: {value[0]} - {value[1]} - {value[3]}"   
    #         print(f"任务名: {task.m_Name} => [" + text + "]")
    # else:
    #     print("委托任务信息失败")
    # print("= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =")