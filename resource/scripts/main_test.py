# -*- coding: utf-8 -*-
# main.py
import os  
import sys
import time
from datetime import datetime

import py_trees
# 获取脚本当前所在目录
current_dir = os.path.dirname(os.path.abspath((__file__)))
sys.path.append(current_dir)
sys.path.append(f"{current_dir}\\quest")
sys.path.append(f"{current_dir}\\tlapi")
sys.path.append(f"{current_dir}\\afapi")


import action
from tlapi.tlapi import TLApi
from quest import game_task
from quest import contract_task
from quest import custom_task
from quest import test_attack
from quest import task
import logging
 
# 关闭DEBUG日志的打印
logging.disable(logging.DEBUG)
 
# 关闭WARNING日志的打印
logging.disable(logging.WARNING)

tl_api = TLApi()

tl_api.print_ver("2024_12_05 test ")
 
    # 自定义任务表
task_list = list(task.task_list)
def game_test():
    time.sleep(2)
    tl_api.profession = "剑匕"
    last_time = time.time()
    task_list = list(task.task_list)
    while True:
        print(tl_api.check_current_schedule("Nesting Grounds"))
        # ett = tl_api.get_sorted_list("Spider Egg")
        # z = tl_api.af_api.api_GetLocalPlayer().m_z
        # if ett :
        #     tl_api.af_api.api_FacingCoordinates(ett[0].m_x, ett[0].m_y , z)

        
        print(111)
        # = = = = = = = 打 印 信 息 = = = = = = = = 
        # tl_api.print_info()
        time.sleep(100)
        continue
        
        game_task.loop(tl_api)
        
        time.sleep(3)

point = [-386240.21875, 490563.34375, -42331.5859375]
def Path_Move(point):
    
    
    move = py_trees.composites.Sequence(name = "路径移动至终点", memory=True)
    move.add_children([action.Path_Move_Position(tl_api, point_list=point)])
    return move
        
if __name__ == '__main__':
    # game_test()
    tree = py_trees.trees.BehaviourTree(Path_Move(point))
    while True:
        time.sleep(0.1)
        try:
            tree.tick()
        except Exception as e:
            print(e)
            break


