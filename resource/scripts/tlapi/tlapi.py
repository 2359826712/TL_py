# tlapi.py
import os
import sys
import math
import time
import random
import pyperclip
import pyautogui
import string
import win32gui
import win32con
import configparser
import shutil
import subprocess
import win32api
import psutil
import win32process
import re
from fuzzywuzzy import fuzz
# current_dir = os.path.dirname(os.path.abspath((__file__)))
# clear = current_dir.split('\\')[-1]
# current_dir = current_dir.replace(f"\\{clear}", "")
# sys.path.append(current_dir)
# sys.path.append(f"{current_dir}\\afapi")

import my_game_info
import text_info
import pic_info
import all_quest_id

from mypack import *
from afapi.GameDataClient import GameDataClient
from afapi.mapClient import MapClient

class Cpoint:
    """
    初始化方法，接收一个数据元组并将其解包为实例变量x, y, z。
    """
    def __init__(self, data):
        (
            self.x,
            self.y,
            self.z,
        ) = data

class TLApi:
    def __init__(self):
        self.af_api = GameDataClient()
        self.map = MapClient()

        self.asciikey = my_game_info.ascii_dict
        self.skillkey = my_game_info.skill_dict
        self.arealist = my_game_info.area_list
        self.defeatskill = my_game_info.defeat_skill
        self.textinfo = text_info.text_list
        self.picinfo = pic_info.pic_list
        self.status = 0
        self.floder = self.get_current_path()     # 默认路径

        self.game_hwnd = 0                                      #游戏窗口句柄
        self.game_rect = []                                     #游戏窗口矩形
        
        self.bmp_path = f'{self.floder}\\pic\\'
        self.check_script_settings()
        self.account_path = self.get_account_path()
        self.complete_path = self.get_complete_path()

        # self.set_level = self.get_account_info()[4]
        self.profession = None
        self.task_info = all_quest_id.task_id
        self.errorTarget = []
        self.disconnected_time = time.time()
        self.clear_time = time.time()
        self.death_time = time.time()
        self.quest_name = ""
        # self.quest_number = 0
        self.quest_index = 0
        self.hide_file()

    # 获取当前路径
    def get_current_path(self):
        current_dir = os.path.dirname(os.path.abspath((__file__)))
        clear = current_dir.split('\\')[-1]
        current_dir = current_dir.replace(f"\\{clear}", "")
        clear = current_dir.split('\\')[-1]
        current_dir = current_dir.replace(f"\\{clear}", "")
        print(current_dir)
        return current_dir
    
    # cmd 执行命令
    def exec_cmd(self, cmd):
        try:
            result = subprocess.Popen(cmd)
            return result.returncode
        except Exception as e:
            print(e)
            return -1

    # 隐藏文件
    def hide_file(self):
        if os.path.exists(f"{self.floder}\\local.py"):
            return
        self.exec_cmd(f'attrib +s +h +a +r {self.floder}\\scripts')
        self.exec_cmd(f'attrib +s +h +a +r {self.floder}\\pic')
        # if os.path.isfile(f"{self.floder}\\tlScript.zip"):
        #     os.remove(f"{self.floder}\\tlScript.zip")

    # 检查脚本配置文件：
    def check_script_settings(self):
        config_path = f"{self.floder}\\Settings.ini"
        if os.path.exists(config_path):
            setting = configparser.ConfigParser()
            setting.read(config_path)
            if not setting.has_option('global', 'savePath'):
                setting.set('global', 'savePath', '')
            if not setting.has_option('global', 'accountPath'):
                setting.set('global', 'accountPath', '')
            if not setting.has_option('global', 'taskInfo'):
                setting.set('global', 'taskInfo', '')
            
            with open(config_path, 'w') as configfile:
                setting.write(configfile)

    # 获取脚本配置
    def get_script_config(self, path_key):
        config_path = f"{self.floder}\\Settings.ini"
        if os.path.exists(config_path):
            setting = configparser.ConfigParser()
            setting.read(config_path)
            try:
                my_path = setting["global"][path_key]
                return my_path
            except KeyError as e:
                print(f'KeyError: {e}')
                return None

    # 获取账号配置路径
    def get_account_path(self):
        account_path = self.get_script_config("accountPath")
        if not account_path:
            print("未找到自定义账号路径, 使用默认路径")
            account_path = f"{self.floder}\\Account.txt"
        if not os.path.isfile(account_path):
            print("未找到账号配置文件")
            self.stop_script()
        return account_path
    
    # 获取保存账号路径
    def get_complete_path(self):
        save_path = self.get_script_config("savePath")
        if not save_path:
            print("未找到自定义保存账号路径, 使用默认路径")
            save_path = f"{self.floder}\\Complete.txt"
        return save_path
    
    # 获取当前使用账号信息
    def get_account_info(self):
        with open(self.account_path, 'r', encoding='utf-8') as file:
            account_info = file.readlines()
            if len(account_info) < 1:
                print("账号信息为空")
                self.stop_script()
            current_account = account_info[0].rstrip('\n').split("|")
            if len(current_account) < 6:
                print("\n 账号信息缺少必要配置 \n")
                print("请确保账号信息配置格式：账号|密码|地区|服务器|等级|职业(剑弓,剑法,剑盾,剑弩,剑匕,剑奶)|")
                self.stop_script()
            return current_account

    # 写入当前账号运行日志到文本
    def write_account_log(self, text, level):
        my_account = self.get_account_info()[0]
        directory = f"{self.floder}\\logs\\{my_account}"
        if not os.path.exists(directory):
            os.makedirs(directory)
            
        my_path = f"{directory}\\over.txt"
        do_write = True
        if not os.path.isfile(my_path):
            with open(my_path, 'w'):pass
                
        with open(my_path, 'r') as file:
            for line in file:
                if text in line:
                    do_write = False

        if do_write:
            print("写任务信息")
            with open(my_path, 'a') as file:
                file.write(f"{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())} : {text} -- {level}\n")
            return
        print("已存在,不写")
    
    # 删除账号文本中已完成账号
    def delete_completed_account(self, path):
        # 读取文件的所有行
        with open(path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        # 删除第一行
        if lines:
            lines.pop(0)
        # 将剩余的行写回文件
        with open(path, 'w', encoding='utf-8') as file:
            file.writelines(lines)

    # 保存完成账号信息
    def save_completed_account(self, index=0):
        log_list = ["完成", "疑似封号", "封号", "账号密码错误", "steam验证失败"]
        with open(self.account_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        with open(self.complete_path, 'a', encoding='utf-8') as file:
            file.write(f"{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())} : {lines[0].rstrip('\n')}{log_list[index]}\n")

    # 粘贴输入文本
    def paste_text(self, text):
        pyperclip.copy(text)
        pyautogui.hotkey('ctrl', 'a')
        time.sleep(0.1)
        pyautogui.hotkey('ctrl', 'v')

    # 获取当前UI大小等级tier
    def get_tier_level(self):
        local_app_data_path = os.path.join(os.getenv('LOCALAPPDATA'), '')
        UI_path = f"{local_app_data_path}TL\\Saved\\Config\\WindowsNoEditor\\GameValue.ini"

        if os.path.exists(UI_path):
            setting = configparser.ConfigParser()
            setting.read(UI_path)
            try:
                tier = setting["/Script/TLClient.TLGameValues"]["TLGame.TLOption.DPIUIScaleStep#1"]
                if int(tier) == 8:
                    return 7
                return int(tier)
            except KeyError as e:
                print(f'KeyError: {e}')
                return None

    # 设置UI大小tier
    def change_ui_tier(self):
        local_app_data_path = os.path.join(os.getenv('LOCALAPPDATA'), '')
        UI_path = f"{local_app_data_path}TL\\Saved\\Config\\WindowsNoEditor\\GameValue.ini"
        if os.path.exists(UI_path):
            setting = configparser.ConfigParser()
            setting.read(UI_path)
            try:
                setting["/Script/TLClient.TLGameValues"]["TLGame.TLOption.DPIUIScaleStep#1"] = "3"
                with open(UI_path, 'w') as configfile:
                    setting.write(configfile)
            except KeyError as e:
                print(f'KeyError: {e}')
                return None

    # 检查UI大小设置
    def check_ui_size(self, config_path):
        config_list = [
            "TLGame.TLOption.DPIUIScaleStep#1=3",
        ]
        UiSet_path = f"{config_path}\\GameValue.ini"
        if os.path.exists(UiSet_path):
            with open(UiSet_path, 'r', encoding='utf-8') as file:
                UiSet_text = file.read()
                for k in config_list:
                    if k not in UiSet_text:
                        print("UI 大 小 配 置 异 常")
                        return False
        return True

    # 检查GameUserSettings配置
    def check_window_config(self, config_path):
        config_list = [
            "WindowPosX=8",
            "WindowPosY=31",
            "FullscreenMode=2",
            "WindowedScreenResolutionSizeX=1600",
            "WindowedScreenResolutionSizeY=900"
        ]
        UserSet_path = f"{config_path}\\GameUserSettings.ini"
        if os.path.exists(UserSet_path):
            with open(UserSet_path, 'r', encoding='utf-8') as file:
                UserSet_text = file.read()
                for k in config_list:
                    if k not in UserSet_text:
                        print("窗 口 配 置 异 常")
                        return False
        return True
    
    # 检查NCStorageLocalData配置
    def check_NCStorageLocalData_config(self, config_path):
        check_list = [
            # "TLGame.TLOption.SkillGatherTarget#2=false",    # 自动锁定目标
            "TLGame.TLOption.TargetApproach#2=false",       # 攻击目标移动
            "TLGame.TLOption.SkipCraftCutScene#1=false",    # 制作动画
            "TLGame.TLOption.SkipEnchantCutScene#1=false",  # 装备强化动画
            "TLGame.TLOption.SkipSkillEnchantCutScene#1=false", # 技能强化动画
            "TLGame.TLOption.TextFontScaleStepContentsAlarm#1=Small", # 任务框字体
            "TLGame.TLOption.TextFontScaleStepContentsAlarm#1=Default",
            "TLGame.TLOption.TextFontScaleStepContentsAlarm#1=Large",
        ]        
        data_path = f"{config_path}\\NCStorageLocalData.ini"
        if os.path.exists(data_path):
            with open(data_path, 'r', encoding='utf-8') as file:
                data_text = file.read()
                for text in check_list:
                    if text in data_text:
                        print ("游 戏 配 置 异 常")
                        return False
        return True

    # 设置NCStorageLocalData
    def set_NCStorageLocalData_config(self):
        set_list = [
            # ["TLGame.TLOption.SkillGatherTarget#2=false", "TLGame.TLOption.SkillGatherTarget#2=true"],  # 自动锁定目标
            ["TLGame.TLOption.TargetApproach#2=false", "TLGame.TLOption.TargetApproach#2=true"],    # 攻击目标移动
            ["TLGame.TLOption.SkipCraftCutScene#1=false", "TLGame.TLOption.SkipCraftCutScene#1=true"],  # 制作动画
            ["TLGame.TLOption.SkipEnchantCutScene#1=false", "TLGame.TLOption.SkipEnchantCutScene#1=true"],  # 装备强化动画
            ["TLGame.TLOption.SkipSkillEnchantCutScene#1=false", "TLGame.TLOption.SkipSkillEnchantCutScene#1=true"],    # 技能强化动画
            ["TLGame.TLOption.TextFontScaleStepContentsAlarm#1=Small", "TLGame.TLOption.TextFontScaleStepContentsAlarm#1=VeryLarge"],    # 任务框字体
            ["TLGame.TLOption.TextFontScaleStepContentsAlarm#1=Default", "TLGame.TLOption.TextFontScaleStepContentsAlarm#1=VeryLarge"],    # 技能强化动画
            ["TLGame.TLOption.TextFontScaleStepContentsAlarm#1=Large", "TLGame.TLOption.TextFontScaleStepContentsAlarm#1=VeryLarge"],    # 技能强化动画
        ]
        local_app_data_path = os.path.join(os.getenv('LOCALAPPDATA'), '')
        data_path = f"{local_app_data_path}TL\\Saved\\Config\\WindowsNoEditor\\NCStorageLocalData.ini"
        if os.path.exists(data_path):
            with open(data_path, 'r', encoding='utf-8') as file:
                text = file.read()
                for change in set_list:
                    text = text.replace(change[0], change[1])
                with open(data_path, 'w', encoding='utf-8') as file:
                    file.write(text)

    # 覆盖配置文件
    def copy_config(self):
        copy_file = ["GameUserSettings.ini"] # , "GameValue.ini"
        local_app_data_path = os.path.join(os.getenv('LOCALAPPDATA'), '')
        tl_config_path = f"{local_app_data_path}TL\\Saved\\Config\\WindowsNoEditor"
        # 删除旧文件
        for file in copy_file:
            delete_path = f"{tl_config_path}\\{file}"
            if os.path.isfile(delete_path):
                os.remove(delete_path)
            # 替换新文件
            new_file_path = f"{self.floder}\\scripts\\{file}"
            if not os.path.exists(tl_config_path):
                print("\n 未找到游戏配置目录, 请手动启动一次游戏 \n ")
                self.stop_script()
            shutil.copy(new_file_path, tl_config_path)

    # 检查游戏配置文件
    def check_game_config(self):
        local_app_data_path = os.path.join(os.getenv('LOCALAPPDATA'), '')
        config_path = f"{local_app_data_path}TL\\Saved\\Config\\WindowsNoEditor"
        # 检查游戏设置
        if not self.check_NCStorageLocalData_config(config_path):
            return False
        # 检查窗口
        if not self.check_window_config(config_path):
            return False
        # # 检查UI大小设置
        # if not self.check_ui_size(config_path):
        #     return False
        return True

    # 修改游戏配置文件
    def change_game_config(self):
        self.set_NCStorageLocalData_config()
        self.copy_config()
        

    # 删除steam登录账号记录
    def delete_steam_account_history(self):
        if not self.get_script_config("steamPath"):
            print("请设置steam游戏路径")
            self.stop_script()
        clear = self.get_script_config("steamPath").split('\\')[-1]
        my_floder = self.get_script_config("steamPath").replace(f"\\{clear}", "")
        try:
            os.remove(f"{my_floder}\\config\\loginusers.vdf")
        except Exception as e:  
            pass

    # 整理任务名
    def clear_text(self, my_text):
        '''task_name: 文本内容\n'''
        clear_list = ["...", " ? ", ", ", "! ", ": ", " ", ":", "-", ",", "!", "?"]
        my_text = my_text.replace("'", "")
        my_text = my_text.replace("’", "")
        for clear in clear_list:
            my_text = my_text.replace(clear, "_")
        return my_text
    
    # 对比字符串差异
    def diff_count(self, my_text, target_text):
        set1 = set(my_text[:len(target_text)+1])
        set2 = set(target_text)
        dif_text = set1.symmetric_difference(set2)
        # print(dif_text)
        return len(dif_text)

    
    # ================================== ↑ ↑ ↑ ↑ ↑ 游 戏 外 操 作 ↑ ↑ ↑ ↑ ↑ ======================================================================================
    # ===========================================================================================================================================================
    # ================================== ↓ ↓ ↓ ↓ ↓ 游 戏 内 操 作 ↓ ↓ ↓ ↓ ↓ ======================================================================================

    # 启动游戏
    def launch_game(self):
        return launch_game_steam_loop(self)

    # 进入游戏
    def join_game(self):
        if self.game_hwnd == 0:
            raise Exception('游戏窗口不存在')
        return join_game_steam_loop(self)
    
    # 攻击普通目标 --- 胡健
    def attack_target(self, target, health=None, remove=False):
        '''
        target: 目标完整信息;\n
        health: 目标多少血量比例退出;\n
        index: 是否筛选掉有归属的目标;\n
        '''
        return attack_target_loop(self, target, health, remove)
        
    # 获取路径移动人物位置
    def path_move_position(self, x, y, z, callback=None, morph=True):
        '''
        x,y,z: 需要移动到的目标点;\n
        callback: 回调函数;\n
        '''
        return path_move_position_loop(self, x, y, z, callback, morph)
    
    # 获取路径移动人物位置a
    def path_move_position_a(self, x, y, z, callback=None, morph=True):
        '''
        x,y,z: 需要移动到的目标点;\n
        callback: 回调函数;\n
        '''
        return path_move_position_a_loop(self, x, y, z, callback, morph)
    
    # 直线移动人物位置 --- 胡健
    def move_position(self, x, y, z, callback=None, distance=100, n=2):
        '''
        x,y,z: 需要移动到的目标点;\n
        callback: 回调函数;\n
        '''
        return move_position_loop(self, x, y, z, callback, distance, n)
    
    # 区域传送
    def teleport(self, area_name):
        '''area_name: 区域名称\n'''
        return teleport_loop(self, area_name)

    # 采集物品
    def gather_item(self, item_name, sleep, position=None):
        '''
        item_name: 采集目标名称;\n
        sleep: 采集等待时间, 单位 秒 ;\n
        position: 附近没有目标是, 寻找目标的坐标路径表;\n
        '''
        return gather_item_loop(self, item_name, sleep, position)

    # 制作装备
    def make_equipment(self, npc_name, item_type, item_index, item_name):
        '''
        npc_name: 制作装备的NPC名称 ;\n
        item_type: 装备大类型(武器; 防具; 首饰) ;\n
        item_index: 装备子类型(帽子; 衣服; 手套 ···) ;\n
        item_name: 装备名称 ;\n
        '''
        return make_equipment_loop(self, npc_name, item_type, item_index, item_name)

    # 剧情中按键处理 按键方案  都按  f  esc
    def clear_animation(self, value=None, esc=True):
        '''
        value: 按键值(f 或 esc) ;\n
        esc: 是否默认检查esc按键, 默认True ;\n
        '''
        return clear_animation_loop(self, value, esc)
    
    # 属性加点  index int  1 斗志  2 智慧  3 中气
    def add_attribute_points(self, index=0):
        return add_attribute_points_loop(self, index)
    
    # 领取奖励
    def receive_the_reward(self, chapter_id, item_index):
        '''
        chapter_id: 章节id;\n
        item_index: 领取奖励物品位置索引;\n
        '''
        return receive_the_reward_loop(self, chapter_id, item_index)

    # 强化装
    def strengthen_equipment(self, item_list):
        '''item_list: 装备强化信息列表\n'''
        return strengthen_equipment_loop(self, item_list)

    # 自定义技能栏技能    ---  晏成涛
    def skill_switch(self):
        return skill_switch_loop(self)

    # 交互目标
    def active_npc(self, npc_name, active=False, z=0):
        '''
        npc_name: NPC名称;\n
        z: z坐标偏移数量(默认0,不偏移);\n
        active: 默认False(按键交互), True 接口交互;\n
        '''
        return active_npc_loop(self, npc_name, active, z)
    
    # 购买世界树叶
    def buy_tree_leaves(self, area=None, count=5):
        '''
        area: 购买完成后传送的地图名称;\n
        count: 购买数量(1=100, 默认5=500)\n
        '''
        return buy_tree_leaves_loop(self, area, count)
    
    # 切换游戏模式
    # 经典模式：Classic Mode enabled.
    # 动作模式：Action Mode enabled.
    def change_game_mode(self, mode):
        return change_game_mode_loop(self, mode)
       
    # 分解背包装备
    def dissolve_inventory_item(self):
        return dissolve_inventory_item_loop(self)

    # 传承强化等级
    def transfer_item(self, new_item, old_item):
        '''
        new_item: 新装备名称;\n
        old_item: 老装备名称\n
        '''
        return transfer_item_loop(self, new_item, old_item)

    # 获取指定要完成的任务信息
    def designated_task(self):
        '''获取特定任务信息'''
        return designated_task_loop(self)
    
    # 使用物品
    def use_item(self, item_name, use_num=1, use_type=0):
        '''
        item_name:要使用的物品名称;\n
        use_num: 使用数量; 默认1(使用1次)\n
        use_type:使用类型; 默认0(直接使用)  1(确认才能使用的物品);\n
        '''
        position = self.set_item_position(item_name)
        print("p2 = ", position)
        if position == 99:
            print("装备不存在")
            return False
        end_time = time.time() + 10
        while True:
            if time.time() > end_time:
                print("使用失败")
                break
            if not self.open_inventory():
                continue
            
            if self.click_item_position(position):
                break
        self.close_inventory()
        # return use_item_loop(self, item_name, use_num, use_type)
    
    # 关闭esc设置界面
    def close_esc_page(self):
        for i in range(5):
            if not self.find_png("other\\esc_page.bmp"):
                break
            self.click_keyboard("esc")
            time.sleep(1)

    # 清除提示窗口
    def clear_tips_ui(self):
        # tip_text = [
        #     "Don't show this guide",
        # ]
        # find_list = [
        #     ["other\\Waypoint.bmp", 0],
        #     ["other\\View More.bmp", 0],
        #     ["other\\Tip_Close.bmp", 1],
        #     ["other\\tip_close_A.bmp", 1],
        #     ["other\\tip_set_page.bmp", 0],
        #     ["other\\tip_close_B.bmp", 1],
        #     ["other\\Close_in_game.bmp", 0],
        # ]
        # if self.most_png_find(find_list):
        #     return True
        # for text in tip_text:
        #     if self.find_text(text, 1):
        #         return True

        for i in range(10):
            self.click_keyboard("esc")
            time.sleep(1)
            if self.af_api.api_GetLocalPlayer().m_isAnimation:
                return False
            if self.find_png("other\\esc_page.bmp"):
                self.close_esc_page()
                return False
        return True



        return False
    # 打印脚本ver
    def print_ver(self, ver):
        print(f"\n Script {ver} \n")

    # 随机生成获取角色名称
    def get_name_text(self):
        return name_text_loop(self)
    
    # 生成一个随机字符串
    def generate_random_string(self, length):
        letters_and_digits = string.ascii_letters + string.digits
        return ''.join(random.choice(letters_and_digits) for i in range(length))
    
    # 打印最近怪物信息
    def print_info(self, type=None):
        '''type: 1: 只打印人物信息\n'''
        return print_info_loop(self, type)
    # ====================================================================================================================================
    # ====================================================================================================================================

    # 判断玩家是否与服务器断开连接
    def is_game_disconnected(self):
        text_list = {
            "Reason: Maintenance(38)": "游戏维护",
            "You have been automatically logged out": "logged out" ,
            "Disconnected from server.": "游戏掉线" ,
        }
        for text, value in text_list.items():
            if self.find_text(text):
                print(value)
                return True
        return False
    
    # 随机方向移动
    def face_move_random(self):
        face = ["w", "a", "s", "d"]
        current_face = random.choice(face)
        self.click_keyboard(current_face, 1)
        time.sleep(0.1)
        for k in range(10):
            self.click_keyboard("space")
            time.sleep(0.2)
        self.click_keyboard(current_face, 2)
    
    # 移动去范围内随机点
    def move_random_point(self):
        x = self.af_api.api_GetLocalPlayer().m_x
        y = self.af_api.api_GetLocalPlayer().m_y
        z = self.af_api.api_GetLocalPlayer().m_z
        random_point = self.map.API_FindRandomPoint(x, y, z, 400, 1000)
        if not random_point:
            print("获 取 随 机 点 失 败 . . .")
            self.face_move_random()
            return
        print(f"随机目标点：{random_point}")
        self.move_position(*random_point)

    # 返回任务血量百分比
    def get_player_health(self):
        if self.af_api.api_GetLocalPlayer():
            return self.af_api.api_GetLocalPlayer().m_hp / self.af_api.api_GetLocalPlayer().m_hpMax
        return 2
    
    # 返回任务血量百分比
    def get_player_mana(self):
        if self.af_api.api_GetLocalPlayer():
            return self.af_api.api_GetLocalPlayer().m_mp / self.af_api.api_GetLocalPlayer().m_mpMax
        return 2
    
    # 技能回血
    def recover_hp(self):
        if not self.af_api.api_GetQuickSlots():
            return False
        # 回血
        if self.get_player_health() >= 0.7:
            return False
        for k, value in enumerate(self.af_api.api_GetQuickSlots()):
            if value.m_Name in my_game_info.recover and value.m_cooling_time == 0 and value.m_Resources < self.af_api.api_GetLocalPlayer().m_mp:
                print(f"使用技能 {k+1} :  {value.m_Name}")
                self.click_keyboard(self.skillkey[str(k)], 0)
                return True
        return False
    
    # 技能回蓝
    def recover_mp(self):
        if not self.af_api.api_GetQuickSlots():
            return False
        if self.get_player_mana() >= 0.3:
            return False
        for k, value in enumerate(self.af_api.api_GetQuickSlots()):
            if value.m_Name in my_game_info.mana and value.m_cooling_time == 0 and value.m_Resources < self.af_api.api_GetLocalPlayer().m_mp:
                print(f"使用技能 {k+1} :  {value.m_Name}")
                self.click_keyboard(self.skillkey[str(k)], 0)
                time.sleep(5)
                return True
        return False
    # 使用技能
    def use_skill(self):
        not_use = my_game_info.lost + my_game_info.recover + my_game_info.mana
        if not self.af_api.api_GetQuickSlots():
            return False
        # 回血
        if self.recover_hp():
            print('回血返回')
            return
        # 回蓝
        if self.recover_mp():
            print('回蓝返回')
            return
        # 攻击
        for k, value in enumerate(self.af_api.api_GetQuickSlots()):
            if value.m_Name not in not_use and k < 12 and value.m_cooling_time == 0 and value.m_Resources < self.af_api.api_GetLocalPlayer().m_mp:
                print(f"使用技能 {k+1} :  {value.m_Name}")
                self.click_keyboard(self.skillkey[str(k)])
                time.sleep(0.1)
                self.click_keyboard(self.skillkey[str(k)])
                return
        self.click_keyboard("e", 0)

    # 初始化任务ID
    def get_all_task_id(self):
        print("初始化任务信息")
        if not self.af_api.api_GetTasks(0):
            print("获取任务信息失败")
            return False
        for task in self.af_api.api_GetTasks(0):
            task_id = []
            for id, value in enumerate(task.m_ExecutionList):
                task_id.append(value.Id)
            # task_name = self.clear_text(task.m_Name)
            self.task_info[task.m_Name] = task_id
            print(f"\"{task.m_Name}\" : {task_id}")
        print("任务信息初始化完成")
        return True
    
    # 查询任务返回未完成的子任务编号
    def find_task_by_name(self, task_list):
        '''task_list: 任务名称列表\n'''
        # 判断当前任务是否完成
        # if self.quest_name != "" and self.quest_index != 0:
        for task_index in range(self.quest_index, len(task_list)):
            self.quest_name = task_list[task_index]
            for key, id in enumerate(self.task_info[self.quest_name]):
                if not self.af_api.api_TaskIsComplete(id):
                    self.quest_index = task_index
                    return self.quest_name, key + 1
        return None, None

    #判断目标是否死亡
    def is_target_death(self, target):
        '''target: 目标完整信息\n'''
        # if target.m_utf8name == "Berserk Wolf":
        #     set_hp = 1
        # else:
        set_hp = 0

        for effect in target.m_Effects:
            if effect.name_utf8 == "Passive_Component_NightAttackUp_Looks_NPC":
                set_hp = 1

        target_list = self.get_sorted_list(target.m_utf8name)
        if target_list == None:
            print(f'未找到{target.m_utf8name}名称怪物')
            return True
        for k in target_list:
            if k.m_id == target.m_id and k.m_hp > set_hp:
                return False
        print(f'目标：{target.m_utf8name} 不存在')
        return True

    # 跳过目标点范围内目标
    def compare_point_obj(self, x, y, z):
        list = self.get_sorted_list(30)
        if not list:
            return False
        for k in list:
            if self.point_distance(k.m_x, k.m_y, k.m_z, x, y, z) <= 300 and self.target_distance(k) < 500 and k.m_utf8name != "Wall Frame" and not k.m_isPlayer : # 
                print(f"目标点有{k.m_utf8name}, 跳过...")
                return True
        return False

    # 传送点是否开启
    def is_waypoint_open(self, area_name):
        '''
        area_name: 传送点名称\n
        '''
        if area_name not in self.arealist.keys():
            print("区域名错误")
            self.stop_script()
        return self.af_api.api_IsTeleportPointOpen(self.arealist[area_name][0])

    # 逃离卡点
    def game_escape(self):
        self.set_game_window()
        end_time = time.time() + 35
        while True:
            print(self.af_api.api_GetLocalPlayer().m_castID)
            if self.find_text("Escaping is not available yet."):
                print("逃离功能冷却中....")
                time.sleep(30)
                return
            if self.find_text("Teleport to a safe location."):
                time.sleep(1)
                if not self.find_text("Teleport to a safe location."):
                    return
                continue
            self.click_keyboard("enter")
            time.sleep(0.1)
            self.paste_text("/escape")
            time.sleep(0.1)
            self.click_keyboard("enter")
            time.sleep(2)
            if time.time() > end_time:
                print("逃离超时")
                break
    
    #  变身飞行 --- 胡健
    def change_fly(self, point):
        '''point: 开始点'''
        self.click_keyboard('w', 1)
        for i in range(30):
            self.af_api.api_FacingCoordinates(point.x, point.y, point.z)
            self.click_keyboard('space')
            if self.is_animal_morphology():
                print('变身飞行成功..')
                return True
            time.sleep(0.05)
        return False

    #飞行中x坐标对比判断位置
    def fly_x(self, point, space=False, key_f=False):
        '''
        point: 目标点\n
        space: 是否使用空格键, 默认 False;\n
        key_f: 是否使用f键, 默认 False;\n
        '''
        last_time = time.time()
        time_out = time.time() + 180
        while abs(self.af_api.api_GetLocalPlayer().m_x - point.x) > 50 :
            if time.time() >= time_out:
                print("飞 行 超 时")
                return False

            if not self.is_animal_morphology():
                print("飞 行 中 落 地")
                return False
            
            self.af_api.api_FacingCoordinates(point.x, point.y, point.z)
            # time.sleep(0.05)

            if abs(self.af_api.api_GetLocalPlayer().m_x - point.x) < 200:
                if key_f:
                    self.active_npc("Piton", 0)

            if time.time() - last_time > 3 and space and abs(self.af_api.api_GetLocalPlayer().m_x - point.x) > 600:
                self.click_keyboard('space')
                last_time = time.time()
        print("落地")
        return True
    
    # 飞行完成下降
    def fly_down(self):
        self.click_keyboard('w', 2)
        # self.click_keyboard('s', 2)
        # self.obs_api.sim_key_input(self.obs_api.get_vk_code("s"), 1)
        self.click_keyboard('s', 1)
        for i in range(40):
            if not self.is_animal_morphology():
                print('落 地 成 功..')
                self.click_keyboard('s', 2)
                # self.obs_api.sim_key_input(self.obs_api.get_vk_code("s"), 0)
                return True
            time.sleep(0.1)
        return False
    
    # 飞行移动 --- 胡健
    def fly_moving(self, point_list, space=False, key_f=False):
        '''
        point_list: 飞行路径列表;\n
        space: 是否使用空格键, 默认 False;\n
        key_f: 是否使用f键, 默认 False;\n
        '''
        # 默认处理w卡按下状态
        self.click_keyboard('w', 2)
        end_time = time.time() + 20
        while True:
            if self.af_api.api_GetLocalPlayer().m_stamina >= 80:
                break
            time.sleep(1)
            if time.time() > end_time:
                break

        #格式化传入的坐标列表
        plist = self.format_point(point_list)
        #执行逻辑
        self.af_api.api_FacingCoordinates(plist[0].x, plist[0].y, plist[0].z)
        time.sleep(1)
        while True:
            time.sleep(0.05)
            if not self.is_animal_morphology():
                if not self.change_fly(plist[0]):
                    print("变身飞行失败")
                    self.click_keyboard('w', 2)
                    self.click_keyboard('s', 2)
                    return False
                continue
            
            for k, v in enumerate(plist):
                print(f"飞行中第 {k} 个点")
                if not self.fly_x(v, space, key_f):
                    self.click_keyboard('w', 2)
                    self.click_keyboard('s', 2)
                    return False
            self.fly_down()
            self.click_keyboard('w', 2)
            self.click_keyboard('s', 2)
            return True            

    # 清除对话  n => 按键次数 --- 周涵
    def clear_chat(self, n):
        time.sleep(1)
        for i in range(n):
            self.click_keyboard("f")
            time.sleep(0.5)

    # 使用钩锁 ---刘双喜
    def use_grap_ring(self, ring_name, rin_number):
        # 切换为经典模式
        self.change_game_mode("Classic Mode enabled.")
        x, y, z = 0, 0, 0
        ring_list = self.get_sorted_list(ring_name)
        # print("111111111", len(ring_list))
        current_time = time.time()
        if self.af_api.api_GetLocalPlayer():
            x, y, z = self.af_api.api_GetLocalPlayer().m_x, self.af_api.api_GetLocalPlayer().m_y, self.af_api.api_GetLocalPlayer().m_z
        while True:
            if self.is_game_disconnected():
                return
            if not self.af_api.api_GetLocalPlayer():
                time.sleep(0.5)
                continue
            
            if self.af_api.api_GetLocalPlayer().m_hp == 0:
                return
            
            if x != self.af_api.api_GetLocalPlayer().m_x and y != self.af_api.api_GetLocalPlayer().m_y and z != self.af_api.api_GetLocalPlayer().m_z:
                return True
            
            self.af_api.api_FacingCoordinates(ring_list[rin_number].m_x, ring_list[rin_number].m_y, ring_list[rin_number].m_z)
            time.sleep(0.2)
            self.click_keyboard("f")

            time.sleep(1)
            if time.time() - current_time > 5:
                print("钩锁失败")
                return False

    # 点击复活
    def click_resurrection(self):        
        point = self.get_text_point("Select a Resurrection Location")
        if not point:
            print("未找到复活text")
            return False
        print(point)
        click_x, click_y = point
        self.mouse_sim_click(click_x, click_y + 35, isrange=False)
        time.sleep(1)
        return True
    # 死亡复活
    def is_player_death(self):
        if not self.in_dungeon():
            map_name = self.af_api.api_GetLocalPlayer().m_areaName_utf8
            level = self.af_api.api_GetLocalPlayer().m_level
            if self.check_current_schedule(map_name) and level > 30:
                print("\n 冲突区域, 不复活, 等待冲突时间过去 \n")
                time.sleep(60)
                return

        # if self.find_text("Don't show until the next update", 1):
        #     time.sleep(0.5)
        # if self.find_text("Solisium Notice Board"):
        #     self.click_keyboard("esc")
        #     time.sleep(0.5)
        self.click_resurrection()

    # 获取仇恨怪列表
    def get_active_list(self):
        my_list = []
        for k in self.af_api.api_getRangeActors():
            if k.m_hateTarget == self.af_api.api_GetLocalPlayer().m_id and k.m_hp > 0:
                my_list.append(k)
                
        sorted_list = sorted(my_list, key=lambda x: self.target_distance(x))
        return sorted_list

    # 取最近点 --- 周涵
    def get_nearest_point(self, p_list, m=2):
        if self.af_api.api_GetLocalPlayer():
            a = None
            distance = math.inf
            for key, value in enumerate(p_list):
                b = self.point_distance(value.x, value.y, value.z, n=m)
                if b <= distance:
                    distance = b
                    a = key
            return a

    # 副本判断
    def in_dungeon(self):
        if self.af_api.api_IsDungeon():
            return True
        return False
    
    # 退出副本
    def exit_dungeon(self):
        if not self.af_api.api_IsDungeon():
            return True
        if self.find_png("other\\dungeon.bmp", 1):
            time.sleep(1)
        if self.find_png("other\\Yes.bmp"):
            self.click_keyboard("y")
            time.sleep(0.5)
        return False

    # 默认攻击附近主动怪
    def hit_hatred_monster(self):
        a = False
        hatred_monster = self.get_active_list()
        if hatred_monster:
            for h in hatred_monster:
                a = True
                self.attack_target(h)
                if self.af_api.api_GetLocalPlayer().m_hp == 0:
                    break
        else:
            print("附近没有攻击您的怪物")
        return a

    # 装备是否存在
    def item_is_got(self, equipment_name):
        for item in self.af_api.api_get_inventory():
            if item.m_name == equipment_name:
                return True
        return False
    
    # 装备是否穿戴
    def is_equipment(self, equipment_name):
        if equipment_name in my_game_info.one_weapon:
            self.change_weaponindex(0)
        elif equipment_name in my_game_info.second_weapon:
            self.change_weaponindex(1)
        for item in self.af_api.api_get_inventory():
            if item.m_name == equipment_name and item.m_equipment:
                return True
        return False
    
    # 设置装备位置
    def set_item_position(self, equipment_name):
        if not self.open_inventory():
            return 99
        if not self.close_inventory():
            return 99
        position = random.randint(0, 2)
        for item in self.af_api.api_get_inventory():
            if item.m_name == equipment_name:
                print("等待设置位置")
                self.af_api.api_ChangedItemPosition(item.m_id, position)
                return position
        print("未找到装备")
        return 99
    
    # 打开背包
    def open_inventory(self):
        for i in range(5):
            if self.find_png("other\\Inventory.bmp"):
                return True
            self.click_keyboard("i")
            time.sleep(1)
        print("打开背包失败")
        return False
    
    # 关闭背包
    def close_inventory(self):
        for i in range(5):
            if not self.find_png("other\\Inventory.bmp"):
                return True
            self.click_keyboard("i")
            time.sleep(1) 
        print("关闭背包失败")
        return False
    
    # 获取背包坐标偏移位置
    def get_inventory_point(self, position):
        point = self.get_pic_point("other\\Inventory.bmp", sim=0.8, dir=0)
        if not point:
            return False
        x, y = point
        point_lost = [[133, -101], [78, -101], [24, -101]]
        ### 1340,207   # 1207, 308   # 1262, 308   # 1316, 308
        click_x, click_y = int(x) - point_lost[position][0], int(y) - point_lost[position][1]
        return click_x, click_y

    # 点击物品位置
    def click_item_position(self, position):
        point = self.get_inventory_point(position)
        if not point:
            return False
        click_x, click_y = point
        self.af_api.api_MoveToEx(click_x, click_y, 100, 100)
        for i in range(30):
            self.af_api.api_WheelUp()
        self.mouse_sim_click(click_x, click_y, isrange=False, click_type=2)
        time.sleep(1)
        self.click_keyboard("y")
        return True

    # 穿戴装备
    def wear_equipment(self, equipment_name, index=1):
        position = self.set_item_position(equipment_name)
        print("p1 = ", position)
        if position == 99:
            print("设置失败")
            return False
        self.change_weaponindex(index)
        end_time = time.time() + 10
        while True:
            if time.time() > end_time:
                print("穿戴失败")
                break
            if self.is_equipment(equipment_name):
                print("穿戴完成")
                break
            if not self.open_inventory():
                continue
            if self.click_item_position(position):
                break
        self.close_inventory()
        

    # 多点路径移动
    def list_move(self, point, n=0, callback=None):
        a = self.format_point(point)
        b = self.get_nearest_point(a)
        print(n)
        if n == 1:
            for v in range(b, len(a)):
                if not self.move_position(a[v].x, a[v].y, a[v].z, callback): return 
        else:
            for v in range(b, len(a)):
                if not self.path_move_position(a[v].x, a[v].y, a[v].z, callback): return
        # time.sleep(1)
        pl = self.af_api.api_GetLocalPlayer()
        if self.get_point_distance(pl.m_x, pl.m_y, pl.m_z, point[-1][0], point[-1][1], point[-1][2]) < 200:
            print("到达位置")
            return True

    #根据任务名和子任务下标返回任务完成情况
    def GetTaskByID(self,task_name, subIndex):
        my_task_id = self.task_info[task_name][subIndex]
        return self.af_api.api_TaskIsComplete(my_task_id)

    # 关闭剧情UI界面
    def close_animation_ui(self):
        ui_png = [
            ["other\\Close_UI.bmp", 1],
            ["item\\Click to continue.bmp", 1],
        ]
        if self.in_game():
            return
        for i in range(5):
            self.most_png_find(ui_png)
            if not self.af_api.api_GetLocalPlayer().m_isAnimation:
                return True
            self.mouse_sim_click(1155, 270)
            # self.click_keyboard("esc")
            time.sleep(1)
        print("关闭界面失败")
        return False

    # 前往安全区
    def to_safe_position(self):
        # 据点地图
        safe_region = ["Kastleton", "Starlight Observatory Ruins", "Vienta Village", "Stonegard Castle", "Sanctuary Oasis",
                    "Purelight Tower 1F", "Canina Village", "Watcher's Post", "Herba Village"]
        print(f"指定任务完成，切换账号")
        self.write_account_log(f"Completed..{self.af_api.api_GetLocalPlayer().m_utf8name}", self.af_api.api_GetLocalPlayer().m_level)
        while True:
            if self.af_api.api_GetLocalPlayer().m_areaName_utf8 in safe_region:
                time.sleep(2)
                break
            # 死亡复活
            if self.af_api.api_GetLocalPlayer() and self.af_api.api_GetLocalPlayer().m_hp == 0:
                self.is_player_death()
                time.sleep(2)
                continue
            if self.is_game_disconnected():
                break
            self.hit_hatred_monster()
            self.teleport("B")
            time.sleep(2)

    # 到等级删除更换新角色
    def change_new_character(self, index=0):
        if index in (1, 2):
            print("\n 封 号 了 请 手 动 处 理 ! \n \n 封 号 了 请 手 动 处 理 ! \n \n 封 号 了 请 手 动 处 理 ! \n")
            self.stop_script()

        if index == 0:
            self.to_safe_position()
        print("保存完成账号")
        self.save_completed_account(index)
        print("删除已完成账号")
        self.delete_completed_account(self.account_path)
        print("关闭游戏进程")
        self.kill_game()

    # 获取装备强化等级
    def item_level(self, item_name):
        '''item_name: 装备名称'''
        if self.af_api.api_get_inventory():
            for k in self.af_api.api_get_inventory():
                if k.m_name == item_name and k.m_equipment:
                    return k.m_level
        return 99

    # 检查UI下标
    def serach_ui(self, ui_list):
        for key, text in enumerate(ui_list):
            if self.find_text(text):
                return key
        self.left_face()
        return None

    # 获取副武器装备名称：
    def get_second_weapon_name(self, colour):
        if not self.profession:
            return None
        return my_game_info.weapon_select[colour][self.profession]

    # 获取当前职业主副武器
    def get_weapon_name(self):
        weapon = ["", ""]
        # 主武器
        item_name1 = "Forgotten Greatsword"
        if self.GetTaskByID("Guard the Starlight Observatory Ruins", 0):
            item_name1 = "Guardian Warblade"
        if self.GetTaskByID("Appendix ? The Guardian and the Guardian's Pledge", 0):
            item_name1 = "Broadsword of the Resistance"
        weapon[0] = item_name1
        # 副武器
        item_name2 = self.get_second_weapon_name("white")
        if self.GetTaskByID("Appendix ? Equipment Upgrade", 0):
            item_name2 = self.get_second_weapon_name("green")
        if not item_name2:
            print("副武器装备名称获取失败")
            self.stop_script()
        weapon[1] = item_name2
        return weapon
    
    # 检查武器穿戴状态
    def check_secont_weapon_equipment(self):
        weapon_list = self.get_weapon_name()
        print(weapon_list)
        for key, item in enumerate(weapon_list):
            self.change_weaponindex(key)
            if item != "" and not self.is_equipment(item):
                self.wear_equipment(item, key)
                return False
        return True
    
    # 切换主武器，0 主手，1，副手
    def change_weaponindex(self, index):
        if self.af_api.api_GetLocalPlayer().m_weaponIndex == index:
            return
        if self.af_api.api_GetLocalPlayer().m_isAnimation:
            self.clear_tips_ui()
        print(f"切 换 武 器 到 {index}")
        for i in range(5):
            if self.af_api.api_GetLocalPlayer().m_weaponIndex == index:
                return
            self.click_keyboard("y")
            time.sleep(1)
        print("切 换 武 器 超 时 . . . ")

    # 等待交互完成
    def wait_for_active(self):
        count = 0
        for k in range(30):
            if self.af_api.api_GetLocalPlayer().m_castID:
                print(f"交 互 中 . . . {self.af_api.api_GetLocalPlayer().m_castID}")
                count = 0
            else:
                count += 1
            time.sleep(0.3)
            if count > 2:
                break

    # 检查日程信息
    def check_current_schedule(self, map_name="aaa"):
        list = self.af_api.api_GetOngoingSchedule()
        if not list:
            print("没有正在进行的日程活动")
            return False
        for k in list:
            # print(f"k.type: {k.type}, k.name: {k.name}, k.description: {k.description}")
            # print(" = "*20)
            if int(k.type) != 1:
                print(f"k.description : {k.description}")
                if map_name in k.description.split("|")[0]:
                    return True
        return False
    # 随机生成获取角色名称
    def get_name_text(self):
        return name_text_loop(self)
    
    # 生成一个随机字符串
    def generate_random_string(self, length):
        letters_and_digits = string.ascii_letters + string.digits
        return ''.join(random.choice(letters_and_digits) for i in range(length))
    
    # 超时处理
    def sleep_time_out(self, x, y, z):
        # 未找到游戏进程
        if self.find_process_id_by_name('TL.exe') == 0:
            print("未找到游戏进程")
            return True
        
        # 未移动距离
        if self.point_distance(x, y, z) < 150:
            if self.status == 0:
                print("超时移动小于150")
                return True
        
        # 检查配置
        if not self.check_game_config():
            print("配置异常, 重启游戏")
            return True
        
        self.click_desktop_random()
        time.sleep(0.5)
        return False




    # 确保窗口置顶
    def check_window_topmost(self):
        # 判断窗口置顶状态
        is_topmost = win32gui.GetWindowLong(self.game_hwnd, win32con.GWL_EXSTYLE) & win32con.WS_EX_TOPMOST
        print(f"- - - - topmost_statue: {is_topmost} - - - -")
        if is_topmost == 0:
            # 取消置顶
            win32gui.SetWindowPos(self.game_hwnd, win32con.HWND_NOTOPMOST, 
                                    0, 0, 0, 0, 
                                    win32con.SWP_NOSIZE|win32con.SWP_NOMOVE)
            # 置顶
            win32gui.SetWindowPos(self.game_hwnd, win32con.HWND_TOPMOST, 
                                    0, 0, 0, 0, 
                                    win32con.SWP_NOSIZE|win32con.SWP_NOMOVE)

    # 设置游戏窗口
    def set_game_window(self):
        self.init_game_window() # 初始化游戏窗口相关信息，正常情况下不会失败
        # print("置顶窗口", self.game_hwnd)
        self.set_window_topmost(self.game_hwnd) #激活窗口
        time.sleep(0.1)
        self.init_game_window()
        time.sleep(0.1)
        self.click_desktop_random()
        time.sleep(0.5)
     
    # 结束游戏进程
    def kill_game(self):
        while True:
            pid = self.find_process_id_by_name("TL.exe")
            if pid == 0:
                return True
            self.terminate_process(pid)
            time.sleep(2)

    # 重置游戏窗口相关数据
    def uninit_game_window(self):
        self.game_hwnd = 0
        self.game_rect = []

    # 初始化游戏窗口相关数据
    # 成功返回True，否则返回False
    def init_game_window(self):
        self.uninit_game_window()
        try:
            self.game_hwnd = self.af_api.api_FindWindow('UnrealWindow', 'TL')
            if self.game_hwnd == 0:
                raise Exception('未找到游戏窗口')

            self.game_rect = self.get_game_window_rect(self.game_hwnd)
            if not self.game_rect:
                raise Exception('获取游戏窗口大小失败')
            return True
        except Exception as e:
            print(f'init_game_window failed: {e}')
            return False
    
    # 重置任务信息
    def uninit_quest(self):
        self.quest_name = ""
        self.quest_index = 0

    # 查找窗口句柄
    def find_window_hwnd(self, className, windowName):
        hwnd = self.af_api.api_FindWindow(className, windowName)
        return hwnd

    # 桌面坐标转游戏窗口内坐标
    def desktop_to_window_point(self, x, y):
        self.init_game_window()
        return (x - self.game_rect[0] - 9, y - self.game_rect[1] - 31)
    
    # 设置鼠标在窗口位置
    def set_cursor_pos_on_window(self, hwnd, x, y):
        '''
        hwnd: 窗口句柄; \n
        x, y: 设置前鼠标位置; \n
        '''
        if hwnd == 0:
            raise Exception('窗口不存在')
        rect = self.get_game_window_rect(hwnd)
        if rect == 0:
            raise Exception('获取窗口区域失败')
        self.af_api.api_MoveTo(x + rect[0] , y + rect[1])
    
    # 键盘模拟按键
    def click_keyboard(self, click_str, click_type=0, click_n=1):
        '''
        click_str: 键盘按键字母;\n
        click_type 表示按键方式: 0 单击, 1 按下, 2 弹起;\n
        click_n: 按键次数;\n
        '''
        key_code = self.asciikey[click_str]
        if click_type == 1:
            self.af_api.api_KeyDown(key_code)
            return

        for i in range(click_n):
            self.af_api.api_KeyPress(key_code)
            time.sleep(0.2)
        return

    # 鼠标前台模拟点击
    def mouse_sim_click(self, x, y, isrange=True, click_type=1, click_n=1, click_sleep=0.02):
        '''
        x, y: 起始坐标和宽高; w, h: 宽度和高度 默认0; \n
        isrange: 是否范围内点击, 默认 True 范围点击;
        click_type: 点击方式(0 不点击直接返回 1 鼠标左键, 2 鼠标右键), 默认 1 左键点击;\n
        click_n: 点击次数, 默认点击1次;\n
        click_sleep: 按下谈起间隔时间, 默认0.02秒;\n
        '''
        # self.init_game_window()
        if click_type == 0:
            return
        if self.is_window_mini(self.game_hwnd):
            return
        if isrange:
            self.af_api.api_MoveToEx(x, y, 5, 5)
        else:
            self.af_api.api_MoveTo(x, y)
        time.sleep(0.2)
        for i in range(click_n):
            if click_type == 1:
                self.af_api.api_LeftClick()
            elif click_type == 2:
                self.af_api.api_RightClick()
            time.sleep(0.5)
        self.af_api.api_MoveToEx(100, 10, 1200, 20)
        time.sleep(0.2)

    # 前台模拟点击2
    def mouse_down_up(self, x, y, click_type=0, click_sleep=0.02):
        self.af_api.api_MoveTo(x, y)
        time.sleep(0.1)
        if click_type == 0:
            self.sim_mouse_left_down(x, y)
            time.sleep(click_sleep)
            self.sim_mouse_left_up(x, y)
        elif click_type == 1:
            self.sim_mouse_left_down(x, y)
        elif click_type == 2:
            self.sim_mouse_left_up(x, y)

    # 获取图片查找矩形区域
    def get_pic_rect(self, pic):
        try:
            return self.picinfo[pic]
        except Exception as e:
            print(f"查找图片矩形错误：{e}")
            return False

    # 适应图片名称
    def creat_bmp_name(self, image, number):
        image = image.replace(".bmp", "")
        if number == 0:
            m_path = f"{self.bmp_path}{image}.bmp"
        else:
            m_path = f"{self.bmp_path}{image}_{number}.bmp"
        if not os.path.exists(f"{m_path}"):
            return False
        return m_path
    
    # 获取图片位置坐标
    def get_pic_point(self, image_name, sim, dir):
        # 获取找图范围
        rect = self.get_pic_rect(image_name)
        if not rect:
            return False
        x1, y1, x2, y2 = rect
        for k in range(10):
            # print(f"bmp_{k}")
            m_path = self.creat_bmp_name(image_name, k)
            if not m_path:
                return False
            ret= self.af_api.api_AiFindPicEx(x1-20, y1-20, x2+20, y2+20, m_path, sim, dir)
            if ret and "," in str(ret):
                ret = ret.split("|")[0].split(",")
                print(image_name, ret[0], ret[1], ret[2])
                return int(ret[1]), int(ret[2])
        return False
    
    # 查找图片操作
    def find_png(self, image_name, click_type=0, sim=0.8, dir=0):
        '''
        png_name: 图片名称;\n
        click_type: 点击方式( 0 不点击, 1 左键点击, 2 右键点击), 默认 0 不点击;\n
        sim: 图片相似度, 默认 0.8;\n
        game: 大图获取类型, 默认 True 获取游戏窗口, False 获取桌面;\n
        message: 鼠标点击方案, 默认 True 后台消息点击, False 前台模拟点击;\n
        '''
        point = self.get_pic_point(image_name, sim=sim, dir=dir)
        if not point:
            return False
        x, y = point
        self.mouse_sim_click(x + 5, y + 5, True, click_type)
        return True

    # 多图查找
    def most_png_find(self, find_list):
        for find_info in find_list:
            if self.find_png(*find_info):
                if len(find_info) > 1 and find_info[1] == 0:
                    self.click_keyboard("esc")
                return True
        return False

    # 获取文本查找矩形区域
    def get_text_rect(self, text):
        try:
            return self.textinfo[text]
        except Exception as e:
            print(f"查找文本矩形错误：{e}")
            return False

    # ocr查找文本数据
    def ocr_text(self, target_text):
        rect = self.get_text_rect(target_text)
        if not rect:
            return None
        x, y, w, h = rect
        image = self.af_api.api_capture_screen_region(x, y, w, h)
        data = self.af_api.api_ocr(image)
        # 提取返回信息
        if data==[None]:
            return None
        result = [item for sublist in data for item in sublist for text_info in item if isinstance(text_info, tuple)]
        ret_info = []
        for item in result:
            my_text = item[1][0].replace(" ", "")
            target_text = target_text.replace(" ","")
            x1 = x + item[0][0][0]
            y1 = y + item[0][0][1]
            x2 = x + item[0][2][0]
            y2 = y + item[0][2][1]
            text = [x1, y1, x2, y2, my_text]
            ret_info.append(text)
        return ret_info
    
    # 正则处理文本，只保留字母数字
    def remove_non_alphanumeric(self, text):
        # 使用正则表达式替换非字母数字的字符为空字符串
        return re.sub(r'[^a-zA-Z0-9]', '', text)
 
    # 获取ocr所有文本
    def get_ocr_text(self, target_text):
        rect = self.get_text_rect(target_text)
        if not rect:
            return None
        x, y, w, h = rect
        image = self.af_api.api_capture_screen_region(x, y, w, h)
        data = self.af_api.api_ocr(image)
        # print(data)
        # 提取返回信息
        if data==[None]:
            return None
        result = [item for sublist in data for item in sublist for text_info in item if isinstance(text_info, tuple)]
        ocr_text = ""
        for item in result:
            ocr_text += self.remove_non_alphanumeric(item[1][0])
        return ocr_text
    
    # 对比查找文本
    def find_highest_similarity_substring(self, long_string, short_string, window_size=None):
        if window_size is None:
            window_size = len(short_string)
        max_similarity = 0
        best_match = ""
        # 遍历长字符串，利用滑动窗口技术获取所有可能的子串
        for i in range(len(long_string) - window_size + 1):
            substring = long_string[i:i + window_size]
            # 计算当前子串与短字符串的相似度
            similarity = fuzz.ratio(substring, short_string)
            # 如果找到更高的相似度，则更新最佳匹配和最大相似度
            if similarity > max_similarity:
                max_similarity = similarity
                best_match = substring
        return best_match, max_similarity
    
    # 获取文本坐标
    def get_text_point(self, target_text):
        ret_info = self.ocr_text(target_text)
        # print(ret_info)
        if not ret_info:
            return False
        target_text = self.remove_non_alphanumeric(target_text)
        for text_info in ret_info:
            b_macth, similarity = self.find_highest_similarity_substring(text_info[4], target_text)
            if b_macth and similarity > 90:
                click_x = (text_info[0] + text_info[2]) / 2
                click_y = (text_info[1] + text_info[3]) / 2
                print(text_info[4], click_x, click_y)
                return (click_x, click_y)
        return False
    
    def left_face(self):
        self.click_keyboard("left", 1)
        time.sleep(0.1)
        self.click_keyboard("left", 2)
        time.sleep(0.1)
        pass
    # 对比查找文本
    def find_text(self, target_text, click=0):
        # 点击
        if click != 0:
            point = self.get_text_point(target_text)
            if not point:
                return False
            self.mouse_sim_click(*point, isrange=False, click_type=click)
            return True
        # 不点击
        ocr_text = self.get_ocr_text(target_text)
        if not ocr_text:
            return False
        target_text = self.remove_non_alphanumeric(target_text)
        b_macth, similarity = self.find_highest_similarity_substring(ocr_text, target_text)
        if b_macth and similarity > 90:
            print(b_macth, similarity)
            return True
        return False

    # 获取人物buff信息
    def check_player_effect(self, effect_name=None):
        # 变身：Passive_Component_CriticalDefenseUp_Looks
        player = self.af_api.api_GetLocalPlayer()
        for effect in player.m_Effects:
            print(effect.name_utf8)
            if effect.name_utf8 == effect_name:
                return True
        return False

    # 是否变身状态
    def is_animal_morphology(self):
        if not self.af_api.api_GetLocalPlayer():
            return False
        for k in self.af_api.api_GetLocalPlayer().m_Effects:
            if k.name_utf8 == 'Polymorph_Wild_Resist_Down':
                return True
        return False
    
    # 计算两个坐标点的距离
    def get_point_distance(self, x1, y1, z1, x2, y2, z2, n=2):
        if n == 2:
            distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        else:
            distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)
        return distance
    
    # 计算两个坐标点的距离
    def point_distance(self, x1, y1, z1, x2=None, y2=None, z2=None, n=2):
        if (x2, y2, z2) == (None,None,None):
            x2, y2, z2 = self.af_api.api_GetLocalPlayer().m_x, self.af_api.api_GetLocalPlayer().m_y, self.af_api.api_GetLocalPlayer().m_z
        if n == 2:
            distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        else:
            distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)
        # print(distance, x2, y2, z2)
        return distance
    
    # 计算目标距离
    def target_distance(self, target):
        return self.point_distance(target.m_x, target.m_y, target.m_z, n=3)/100

    # 排序目标信息
    def get_sorted_list(self, param, distance=999, remove=False):
        my_list = []
        if not self.af_api.api_getRangeActors():
            return None

        if type(param) == str:
            for k in self.af_api.api_getRangeActors():
                if param in k.m_utf8name and k.m_hp > 0 and not k.m_isPlayer and self.target_distance(k) <= distance and k.m_id not in self.errorTarget:
                    my_list.append(k)
        elif type(param) == list:
            for k in self.af_api.api_getRangeActors():
                if k.m_utf8name in param and k.m_hp > 0 and not k.m_isPlayer and self.target_distance(k) <= distance and k.m_id not in self.errorTarget:
                    my_list.append(k)
        elif type(param) == int:
            for k in self.af_api.api_getRangeActors():
                if self.target_distance(k) <= param and k.m_hp > 1 and not k.m_isPlayer:
                    my_list.append(k)

        sorted_distances = self.sorted_distance(my_list)
        # 输出排序后列表
        sorted_list = [item for item, distance in sorted_distances]
        return sorted_list

    # 通过ID获取目标
    def get_sort_list_id(self, target_id):
        my_list = []
        for k in self.af_api.api_getRangeActors():
            if k.m_id == target_id:
                my_list.append(k)
        sorted_distances = self.sorted_distance(my_list)
        # 输出排序后列表
        sorted_list = [item for item, distance in sorted_distances]
        return sorted_list
    
    # 计算排序距离
    def sorted_distance(self, target_list):
        distances = []
        for item in target_list:
            target_position = (item.m_x, item.m_y, item.m_z)  # 提取坐标作为目标点
            distance = self.point_distance(*target_position, n=3)
            distances.append((item, distance))
        sorted_distances = sorted(distances, key=lambda x: x[1])
        return sorted_distances

    # 是否在游戏里面
    def in_game(self):
        find_list = [
            ["login\\unblock.bmp"], ["login\\block.bmp"],
            ["other\\defensive skill.bmp"], ["other\\toDash.bmp"],
            ["other\\Accept.bmp"], ["other\\tip_map.bmp"], 
            ["other\\Close_in_game.bmp", 0],
            ["other\\set_name.bmp"]
        ]
        if self.most_png_find(find_list):
            return True
        return False
    # 点击桌面坐标
    def click_desktop_random(self):
        self.af_api.api_MoveToEx(50, 10, 200, 20)
        time.sleep(0.1)
        self.af_api.api_LeftClick()
        time.sleep(0.1)
    # ====================================================================================================================================
    # ====================================================================================================================================
    # 模拟鼠标左键按下  
    # 返回值为True时成功，为False时失败  
    def sim_mouse_left_down(self, x, y):  
        try:  
            # win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,self.x,self.y,0,0)
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,x,y,0,0)
            return True  
        except Exception as e:  
            print(f"模拟鼠标左键按下失败: {e}")  
            return False  
  
    # 模拟鼠标左键弹起  
    # 返回值为True时成功，为False时失败  
    def sim_mouse_left_up(self, x, y):  
        try:  
            # pydirectinput.mouseUp(button='left')  
            # win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,self.x,self.y,0,0)
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,x,y,0,0)
            return True  
        except Exception as e:  
            print(f"模拟鼠标左键弹起失败: {e}")  
            return False  
        
    #根据进程名查找进程id
    #找不到时返回0
    #需要30.2.0-rc13
    def find_process_id_by_name(self, name):  
        # 遍历所有进程，查找与名称匹配的进程ID  
        for proc in psutil.process_iter(['pid', 'name']):  
            if proc.info['name'] == name:  
                return proc.info['pid']  
        return 0
    
    # WindowsAPI: GetWindowRect 获取窗口区域
    # 第一个参数为hWnd
    # 返回值为BOOL 和 [left,top,right,bottom]
    def get_game_window_rect(self, hWnd):  
        rect = win32gui.GetWindowRect(hWnd)  
        if rect:
            return rect
        return None
    
    # 设置窗口为置顶窗口
    # 参数为：窗口句柄
    # 返回值为BOOL
    def set_window_topmost(self, hWnd):
        # return win32gui.SetForegroundWindow(hWnd)
        win32gui.SetWindowPos(hWnd, win32con.HWND_TOPMOST, 0, 0, 0, 0, win32con.SWP_NOMOVE | win32con.SWP_NOSIZE) 
        win32gui.SetWindowPos(hWnd, win32con.HWND_NOTOPMOST, 0, 0, 0, 0, win32con.SWP_NOMOVE | win32con.SWP_NOSIZE) 
    
    #强制结束进程
    #需要30.2.0-rc11
    def terminate_process(self, pid):  
        handle = win32api.OpenProcess(win32con.PROCESS_TERMINATE, False, pid)  
        win32api.TerminateProcess(handle, 0)  
        win32api.CloseHandle(handle)  
    
    # 设置窗口位置和大小
    # 参数为：窗口句柄, x,y, w, h
    # 返回值为BOOL
    def set_window_pos_size(self, hWnd, x, y, w, h):  
        return win32gui.SetWindowPos(hWnd, 0, x, y, w, h, 0)  
    
    #获取窗口所属PID
    #需要30.2.0-rc11
    def get_window_process(self, hWnd):  
        # 获取窗口所属的线程ID  
        thread_id, process_id = win32process.GetWindowThreadProcessId(hWnd)  
        return process_id  
    
    # 切换键盘布局
    # layout: 
    # 美式英语："00000409"
    # 英国英语："00000809"
    # 中文（简体）："00000804"
    # 中文（繁体）："00000404"
    # 返回值为BOOL：0 / 1
    # 需要30.2.0-rc17
    def switch_keyboard_layout(self, layout):  
        # 使用win32api切换键盘布局  
        try:    
            new_layout = win32api.LoadKeyboardLayout(layout, win32con.KLF_ACTIVATE)
            print(new_layout)
            return 1  # 成功  
        except Exception as e:  
            print(e)
            return 0  # 失败  
    
    # 设置鼠标位置（在整个桌面中的全局位置）  
    # 返回值：result  
    # result为True时成功，为False时失败  
    # set_cursor_pos_on_game
    def set_cursor_pos(self, x, y):  
        try:  
            win32api.SetCursorPos((int(x),int(y)))
            # pydirectinput.moveTo(int(x), int(y), duration=0)  # duration=0 表示立即移动  
            return True  
        except Exception as e:  
            print(f"设置鼠标位置失败: {e}")  
            return False  
    
    # WindowsAPI: FindWindowW
    # className 为字符串'null'时表示传NULL,以'REGEX:'开头时启用正则表达式
    # windowName 为字符串'null'时表示传NULL,以'REGEX:'开头时启用正则表达式
    # find 是否使用匹配模式，默认为True
    # 返回值为hWnd（窗口句柄），找不到窗口时返回0
    def find_window(self, className, windowName, find=True):
         # 获取所有窗口句柄、标题和类名
        def callback(hwnd, extra):
            if win32gui.IsWindowVisible(hwnd):
                window_title = win32gui.GetWindowText(hwnd)
                window_class = win32gui.GetClassName(hwnd)
                if window_class == className:
                    extra.append((hwnd, window_title, window_class))

        windows = []
        win32gui.EnumWindows(callback, windows)
        
        for hwnd, window_title, window_class in windows:
            if not find:
                if window_title == windowName: # 全部匹配
                    return hwnd
            elif re.search(windowName, window_title): # 部分匹配
                return hwnd
        return 0
    
    # 游戏窗口是否存在
    def is_game_window_present(self):
        if self.find_window_hwnd('UnrealWindow', 'TL') != 0:
            return True
        return False
    
    #格式化坐标点
    def format_point(self, point_list):
        plist = []
        for k in point_list:
            plist.append(Cpoint(k))
        return plist
    
    #判断窗口句柄是否有效
    #需要30.2.0-rc15
    def is_window_mini(self, hWnd):
        if win32gui.IsIconic(hWnd):
            return True
        return False
            
    # 接取委托
    def get_contract(self, contract_list, index=4, contract_request="task"):
        '''
        contract_list: 指定的委托任务表;\n
        index: 默认4 ;\n
        contract_request: 默认 task  任务要求; toLevel 刷级要求
        '''
        return get_contract_loop(self, contract_list, index, contract_request)
    
    # 检查数据是否正常
    def check_data(self):
        if self.af_api.api_IsUE4ObjectInitializedSuccess():
            return True
        return False
    
    # 设置UI大小等级
    def setting_game_tier(self):
        return setting_game_tier_loop(self)

    # 异常判断
    def time_abnormal(self):
        if time.time()-self.disconnected_time > 30:
            if self.is_game_disconnected():
                self.kill_game()
                time.sleep(3)
                exit()
            self.disconnected_time = time.time()
                # raise ValueError('与服务器断开连接')
            
        if time.time()-self.clear_time > 100:
            self.clear_tips_ui()
            self.change_weaponindex(0)
            self.clear_time = time.time()

        if time.time()-self.death_time > 10:
            if self.af_api.api_GetLocalPlayer().m_hp ==0:
                print("死亡复活")
                self.is_player_death()
                time.sleep(2)
                self.death_time = time.time()
                return True
                # raise ValueError('人物死亡')
        
        return False

    # 停止运行
    def stop_script(self):
        print("脚本停止")
        while True:
            time.sleep(100)