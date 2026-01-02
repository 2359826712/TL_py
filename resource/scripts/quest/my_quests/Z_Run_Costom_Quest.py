import os
import time

from tlapi import TLApi
from quest.my_quests import Z_Tianwentai_Contract

contract_list = [
        # 骇鸟平原
        "A Mysterious Craft",
        "The Source of the River's Pollution",
        "Clear Water",
        "Fashionably Feathered Garments",
        "Effects of the Moon Lantern Flower",
        "How to Cook a Great Stew",
        "Observational Quillix Research",

        # 殷红林
        "Giant Spider Hunting",
        "Culling the Clutter" ,
        "Preparing Witch's Brew",
        "The Wealth of the Woods",
        "A Natural Imbalance",
        "Alleviating Achy Joints",
        "Anonymous Anguished Plea",

        # 白熊原
        "Unsettling Weather",
        "Wendy's Request",
        "Shamans' Plot",
        "Looted Food",
        "Destroy the Ritual Tools",
        "Nothing Beats Quality Cast Iron!",
        "Finely Crafted Axe Handle",
        "How to Deal with Scoundrels",
        "Call Forth the Stone God",
        "An Unexpected Collectible",
        "Baddies in the Field",
        "Hat-Wearing Rascals",
        "Shadow of the Stars",
]

def execute_tasks(n, tl_api: TLApi):
    # 分解背包物品
    tl_api.dissolve_inventory_item()

    # 截取委托
    def get_contract(contract_list, index=10):
        if tl_api.find_text("Contract List"):
            if index == 5:
                tl_api.find_text("Contract List", 1)
                time.sleep(1)
                tl_api.find_text("Refresh", 1)
                for a in range(len(contract_list)):
                    if len(tl_api.af_api.api_GetTasks(1)) == 5:
                        print("已接取想要的任务")
                        break
                    if not tl_api.af_api.api_GetLocalPlayer().m_ContractPoint:
                        print("委托卷已用完，等待明天刷新")
                        tl_api.click_keyboard("w")
                        return
                    if tl_api.find_text(contract_list[a], 1):
                        time.sleep(1)
                        tl_api.find_text("Accept", 1)
                        time.sleep(1)
                if len(tl_api.af_api.api_GetTasks(1)) == 0:
                    print("全部未找到，默认第一个并刷新")
                    tl_api.click_mouse(450, 200)
                    time.sleep(1)
                    tl_api.find_text("Accept", 1)
                    time.sleep(1)
                    tl_api.find_text("Accepted Contracts", 1)
                    time.sleep(1)
                    if tl_api.af_api.api_GetTasks(1):
                        task_info1 = tl_api.af_api.api_GetTasks(1)
                        for task1 in task_info1:
                            if task1.m_Name not in contract_list:
                                tl_api.find_text(task1.m_Name, 1)
                                time.sleep(1)
                                tl_api.find_text("Abandon", 1)
                                time.sleep(1)
                                if tl_api.find_text("Abandon the contract?"):
                                    tl_api.click_keyboard("y")
                                    print("删除完成")
                                    time.sleep(0.2)
                    tl_api.find_text("Contract List", 1)
                    time.sleep(1)
                    tl_api.find_text("Refresh", 1)

                end_time = time.time() + 30
                while True:
                    if tl_api.find_text("Contract List"):
                        time.sleep(0.5)
                        tl_api.click_keyboard("w")
                        time.sleep(0.5)
                    else:
                        break
                    current_time = time.time()  # 获取当前时间
                    if current_time >= end_time:  # 检查是否达到结束时间
                        print("已达到固定时间，退出循环。")
                        tl_api.click_keyboard("w")
                        break  # 跳出循环
            print("沒有contract_png_colour")


    # 交互委托任务NPC 打开委托任务界面
    def active_contract_npc(npc_name):
        if tl_api.find_text("Contract List"):
            return True
        
        if tl_api.find_text("See Contract Objectives", 1):
            return False
        
        point = -342220.125, 559835.0, -40189.59375
        if tl_api.point_distance(*point, n=3) > 200:
            tl_api.path_move_position(-342220.125, 559835.0, -40189.59375)
            return False

        tl_api.active_npc(npc_name, active=True)
        time.sleep(1.5)
        return False
    
    # 放弃任务
    def abandon_contract(contract_name):
        if not tl_api.find_text("Accepted Contracts", 1):
            time.sleep(0.5)
        if tl_api.find_text(contract_name, 1):
            time.sleep(0.5)
            if tl_api.find_text("Abandon", 1):
                time.sleep(0.5)
                if tl_api.find_text("Abandon the contract?"):
                    tl_api.click_keyboard("y")
                    print("删除完成")
                    time.sleep(0.2)


    ### 执行委托
    if not tl_api.af_api.api_GetTasks(1):
        if not tl_api.af_api.api_GetLocalPlayer().m_ContractPoint:
            print("委托卷已用完，等待明天刷新")
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Starlight Observatory Ruins"):
            tl_api.teleport("Starlight Observatory Ruins")
            return
        if not active_contract_npc("Ilira"):
            return
        
        tl_api.find_text("Contract List", 1)
        get_contract(contract_list, 5)
        return


    for task in tl_api.af_api.api_GetTasks(1):
        if task.m_Name not in contract_list:
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Starlight Observatory Ruins"):
                tl_api.teleport("Starlight Observatory Ruins")
                return
            if not active_contract_npc("Ilira"):
                return
            abandon_contract(task.m_Name)
            return
         
    if tl_api.find_text("Contract List"):
        tl_api.click_keyboard("w")
        return

    Z_Tianwentai_Contract.contract_quest(tl_api)

            