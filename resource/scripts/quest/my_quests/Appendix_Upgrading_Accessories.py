import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    # 关闭剧情UI
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.close_animation_ui()
        return
    def have_accessory_stone():
        for item in tl_api.af_api.api_get_inventory():
            if item.m_name == "Quality Accessory Growthstone":
                if item.m_count >2:
                    return True
        return False
    def reward_accessory_stone():
        last_time = time.time()
        while True:
            if tl_api.find_text("Chapter 3: Veterans", 1):
                tl_api.mouse_sim_click(855,225)
                if tl_api.find_text("Claim Reward", 1):
                    time.sleep(1)
                    break
            else:
                print('打开宝典')
                tl_api.click_keyboard('j')
            time.sleep(1)
            if time.time() - last_time > 60:
                break
     
        # 关闭
        if tl_api.find_text("Codex"):
            tl_api.click_keyboard('esc')
            time.sleep(0.8)
            return True
        
    if quest_number == 1:
        if not have_accessory_stone():
            print("奖励未自动给予")
            if not reward_accessory_stone():return
            return

        if not tl_api.is_equipment("Necklace of Endurance"):
            tl_api.wear_equipment("Necklace of Endurance", tl_api.af_api.api_GetLocalPlayer().m_weaponIndex)
            return

        upgrade_list = {"Necklace of Endurance" : 1}
        tl_api.strengthen_equipment(upgrade_list)
  