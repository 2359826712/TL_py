import py_trees
import action
import sys
import os
from tlapi import *
from tlapi.tlapi import TLApi

# 获取脚本当前所在目录
current_dir = os.path.dirname(os.path.abspath((__file__)))
sys.path.append(current_dir)
sys.path.append(f"{current_dir}\\quest")
sys.path.append(f"{current_dir}\\tlapi")
sys.path.append(f"{current_dir}\\afapi")
sys.path.append(f"{current_dir}\\action")
tl_api = TLApi()
point = [-386240.21875, 490563.34375, -42331.5859375]
def Path_Move(point):
    move = py_trees.composites.Sequence(name = "路径移动至终点", memory=True)
    move.add_children([action.Path_Move_Position(tl_api,point)])
    return move
if __name__ == '__main__':
    while True:
        tree = py_trees.trees.BehaviourTree(Path_Move(point))
        try:
            tree.tick()
        except Exception as e:
            print(e)
            break