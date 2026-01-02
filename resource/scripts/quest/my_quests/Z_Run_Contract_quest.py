import os
import time

from tlapi import TLApi
from quest.my_quests import Z_Perform_delegated_tasks

QUESTPATH = f'{os.getcwd()}\\resource'





def execute_tasks(n, tl_api: TLApi):
    index = 1
    contract_list_1 = [
        "Forest Watchers",
        # "How to Raid Monsters",
        "Purelight Hill Vegetation Study",
    ]
    contract_list_2 = [
        "Shattered Temple Device",
        "A Weapon Crafter's Favor",
    ]
    contract_list_3 = [
    "New Winter Clothes",
    "Forest Watchers",
    "Flowers That Feed on Darkness",
    "Tasty Boar Meat",
    "Broken Purification Stone Removal",
    "Pure Rage",
    "Cart Robbery",
    "Dark Magic Side Effects",
    "War Without End",
    # "Purelight Hill Vegetation Study",
    "How to Raid Monsters",
    "Wizardly Research",
    "Traces of Dark Magic",
    "Purification in Progress",
    "Flora Filled with Darkness",
    "Why There, of All Places?",
    "In the Name of Mitran Research",
    "The Oldest Creations",
    "An Ancient Silver Weapon",
    "Contaminated Forest Protector",
    "Contamination Spread Through Grass",
    "Research on Purification Efficacy",
    "Collecting Crafting Materials",
    "The Hottest Trend: Boar Fur Cloaks",
    # "How to Hunt Boars",
    # "on a Fragrant Hill",
]
    

    

    # 查找委托
    def find_text(contract_list, x, y, w, h, click=0):
        format_contract_list = []
        for contract1 in contract_list:
            format_contract_list.append(contract1.replace(" ", ""))
        image = tl_api.af_api.api_capture_screen_region(x, y, w, h)
        data = tl_api.af_api.api_ocr(image)
        # 提取返回信息
        result = [item for sublist in data for item in sublist for text_info in item if
                isinstance(text_info, tuple)]
        ret_info = []
        for item in result:
            my_text = item[1][0].replace(" ", "")
            # target_text = target_text.replace(" ", "")
            x1 = x + item[0][0][0]
            y1 = y + item[0][0][1]
            x2 = x + item[0][2][0]
            y2 = y + item[0][2][1]
            text = [x1, y1, x2, y2, my_text]
            ret_info.append(text)

        for contract in ret_info:
            if contract[4] in format_contract_list:
                click_x = (contract[0] + contract[2]) / 2
                click_y = (contract[1] + contract[3]) / 2
                tl_api.mouse_sim_click(click_x, click_y, isrange=False, click_type=click)
                time.sleep(0.5)
                tl_api.mouse_sim_click(1284, 870, isrange=False)
                time.sleep(0.5)
                return
            
    # 放弃未指定委托任务
    def abandon_contract(contract_name):
        tl_api.find_text("Accepted Contracts", 1)
        time.sleep(0.5)
        find_text([contract_name], 535, 182, 498, 615, click=1)
        time.sleep(0.5)
        tl_api.click_keyboard("y")
        time.sleep(0.5)
    

    # 分解背包物品
    tl_api.dissolve_inventory_item()


    # 判断地区冲突时，有无和平地区委托
    def schedule_contract(contract_list):
        def contrast_contract():
            get_contract =tl_api.af_api.api_GetTasks(0)
            if get_contract:
                for contract in get_contract:
                    if contract.m_Name in contract_list:
                        return True
                return False
            return False
        if tl_api.check_current_schedule("Shattered Temple") and not contrast_contract(contract_list):
            return False
        return True

    # 获取任务
    def get_contract(contract_list, index=10):
        for contract in contract_list:
            if tl_api.find_text(contract):
                tl_api.click_text(contract, index)
                return True
        return False
    # 交互委托任务NPC 打开委托任务界面
    def active_contract_npc(npc_name):
        if tl_api.find_text("Contract List"):
            return True
        
        # if tl_api.find_text("See Contract Objectives", 1):
        #     return False
        
        point = -356871.5, 456979.15625, -41439.75
        if tl_api.point_distance(*point, n=3) > 200:
            tl_api.path_move_position(-356871.5, 456979.15625, -41439.75)
            return False

        tl_api.active_npc(npc_name, active=True)
        time.sleep(1.5)
        return False
    

    contract_list = contract_list_1
    
    # 判断日程
    if not tl_api.check_current_schedule("Shattered Temple"):
        print("神庙和平，可接取神庙任务")
        contract_list.extend(contract_list_2)
        print(len(contract_list))
    

    # 缺少判断  决定使用兼容打怪的委托 / 只采集的委托 
    # 从 162 - 182 的判断
    if index == 2:
        contract_list = contract_list_3
    
    if schedule_contract(contract_list_1):
        def active_waypoint():
            if tl_api.point_distance(-293385.03125, 473736.21875, -48313.64453125) > 200:
                tl_api.path_move_position(-293385.03125, 473736.21875, -48313.64453125)
            tl_api.active_npc('Waypoint')
            time.sleep(1.5)
            tl_api.clear_animation("esc")

        if tl_api.is_waypoint_open("Shattered Temple") == False:
            # 如果在哪些地图，可以不用传送，直接跑
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Purelight Tower 1F", "Purelight Tower 2F","Purelight Tower","Purelight Hill","Shattered Temple"):
                active_waypoint()
                return
            tl_api.teleport("Purelight Tower")  # 传送最近的传送点
            time.sleep(1)
            return
    
    ### 执行委托
    if not tl_api.af_api.api_GetTasks(1) or not schedule_contract(contract_list_1):
        if not tl_api.af_api.api_GetLocalPlayer().m_ContractPoint:
            print("委托卷已用完，等待明天刷新")
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Purelight Tower 1F", "Purelight Tower 2F"):
            tl_api.teleport("Purelight Tower")
            return
        if not active_contract_npc("Yohan"):
            
            return
        
        if tl_api.find_text("Contract List", 1):
            if not tl_api.find_text("You can refresh the list after you sign 1 or more contracts above."):
                tl_api.mouse_sim_click(785, 870, isrange=False)

            tl_api.get_contract(contract_list,5,"toLevel")
            # get_contract(contract_list, 5)
            return
    
    # 放弃未定义任务
    for task in tl_api.af_api.api_GetTasks(1):
        if task.m_Name not in contract_list_1 and task.m_Name not in contract_list_2:
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Purelight Tower 1F", "Purelight Tower 2F"):
                tl_api.teleport("Purelight Tower")
                return
            if not active_contract_npc("Yohan"):
                return
            abandon_contract(task.m_Name)
            return
    
    # 关闭界面
    if tl_api.find_text("Contract List"):
        tl_api.click_keyboard("w")
        return
    
    Z_Perform_delegated_tasks.contract_quest(tl_api)



    