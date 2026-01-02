import py_trees
from tlapi.tlapi import TLApi

import math
import time



class Lag_Point(py_trees.behaviour.Behaviour):

    def __init__(self, tl_api:TLApi,name="移动过程中有没有卡点"):
        super(Lag_Point, self).__init__(name)
        self.tl_api = tl_api
        self.current_x = None
        self.current_y = None
        self.current_z = None
        self.last_check_time = time.time()
        self.blackboard = self.attach_blackboard_client()
        
        # self.blackboard.register_key(key="moveTo/target_position", access=py_trees.common.Access.WRITE)
        # self.blackboard.moveTo.target_position=None
        self.blackboard.register_key(key="moveTo/path_list", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/path_list", access=py_trees.common.Access.READ)#READ
        self.blackboard.register_key(key="moveTo/target_position", access=py_trees.common.Access.WRITE)
        self.blackboard.set("moveTo/target_position",None)
        self.blackboard.register_key(key="moveTo/target_position", access=py_trees.common.Access.READ)#READ
        self.blackboard.register_key(key="moveTo/jump_number", access=py_trees.common.Access.WRITE)
    # 这个方法在行为树开始执行之前被调用，用于进行一些初始化工作。例如，打开网络连接或初始化硬件
    def setup(self, **kwargs: int) -> None:     
        pass
    
    # 当行为从非运行状态（Status.SUCCESS或Status.FAILURE）转换到运行状态（Status.RUNNING）时，这个方法会被调用。
    def initialise(self) -> None:
        # print(99999999999999999999999999999)
        # self.current_x = self.tl_api.af_api.api_GetLocalPlayer().m_x
        # self.current_y = self.tl_api.af_api.api_GetLocalPlayer().m_y
        # self.current_z = self.tl_api.af_api.api_GetLocalPlayer().m_z
        # self.last_check_time = time.time()
        pass

    # 这是行为的主要执行方法，它在每个行为树的“tick()”中被调用。这个方法应返回一个状态，表示该行为的执行结果（成功、失败或运行中）。
    def update(self) -> py_trees.common.Status:
        target_position = self.blackboard.get("moveTo/target_position")
        if not self.current_x and not self.current_y and not self.current_z:
            self.current_x = self.tl_api.af_api.api_GetLocalPlayer().m_x
            self.current_y = self.tl_api.af_api.api_GetLocalPlayer().m_y
            self.current_z = self.tl_api.af_api.api_GetLocalPlayer().m_z
        
        print("判断移动卡点")
        if target_position and self.tl_api.af_api.api_GetLocalPlayer().m_isMove:
            print(f"{time.time() - self.last_check_time}秒")
            if time.time() - self.last_check_time >= 2:
                print("每两秒判断一次")
                if self.tl_api.point_distance(self.current_x,self.current_y,self.current_z) < 300:
                    print("移动卡点")
                    self.current_x = self.tl_api.af_api.api_GetLocalPlayer().m_x
                    self.current_y = self.tl_api.af_api.api_GetLocalPlayer().m_y
                    self.current_z = self.tl_api.af_api.api_GetLocalPlayer().m_z
                    self.last_check_time = time.time()
                    return py_trees.common.Status.SUCCESS
                else:
                    print("移动没卡点")
                    self.blackboard.moveTo.jump_number = 0
                    self.current_x = self.tl_api.af_api.api_GetLocalPlayer().m_x
                    self.current_y = self.tl_api.af_api.api_GetLocalPlayer().m_y
                    self.current_z = self.tl_api.af_api.api_GetLocalPlayer().m_z
                    self.last_check_time = time.time()
                    return py_trees.common.Status.FAILURE
            return py_trees.common.Status.FAILURE
            # else:
            #     print("移动中")
            #     if self.tl_api.point_distance(*target_position)<=200:
            #         path_move=self.blackboard.get("moveTo/path_list").pop(0)
            #         if len(self.blackboard.get("moveTo/path_list"))>0:
            #             print("还有路径目标点")
            #             self.blackboard.moveTo.path_list = self.blackboard.get("moveTo/path_list")
            #             print(*self.blackboard.moveTo.path_list[0])
            #             print(len(self.blackboard.get("moveTo/path_list")))
            #             self.blackboard.moveTo.target_position = self.blackboard.moveTo.path_list[0]
            #         else:
            #             self.blackboard.moveTo.path_list = None
            #         return py_trees.common.Status.FAILURE
            #     return py_trees.common.Status.RUNNING
            
        print("还没有设置目标点或者还没移动,无需判断移动卡点")
        return py_trees.common.Status.FAILURE
        

    # 当行为从运行状态（Status.RUNNING）转换到非运行状态（Status.SUCCESS或Status.FAILURE）时，这个方法会被调用。通常用于进行一些清理工作。
    def terminate(self, new_status: py_trees.common.Status) -> None:
        pass

    # 法在行为树停止执行后被调用，用于释放资源。
    def shutdown(self) -> None:
        pass