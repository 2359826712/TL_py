import py_trees
from tlapi.tlapi import TLApi
import math


class Jump_Point(py_trees.behaviour.Behaviour):

    def __init__(self,tl_api:TLApi,name="是否与物品/npc坐标重合"):
        super(Jump_Point, self).__init__(name)
        self.tl_api = tl_api
        self.blackboard = self.attach_blackboard_client()
        self.skip_list = [
            "Akidu Magic Transport Device", "Small Wooden Barricade", "Tradepack Cart", "Fruit Tree", "Moonstone",
            "Gigantic Moonstone", "Harrison", "Titan Cargo Sealstone", "Waypoint"
        ]
        # self.blackboard.register_key(key="moveTo/target_position", access=py_trees.common.Access.WRITE)
        # self.blackboard.moveTo.target_position=None
        self.blackboard.register_key(key="moveTo/path_list", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/path_list", access=py_trees.common.Access.READ)#READ
        self.blackboard.register_key(key="moveTo/target_position", access=py_trees.common.Access.WRITE)
        self.blackboard.register_key(key="moveTo/target_position", access=py_trees.common.Access.READ)#READ
        self.blackboard.register_key(key="moveTo/path_list_index", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/path_list_index", access=py_trees.common.Access.READ)#READ
    # 这个方法在行为树开始执行之前被调用，用于进行一些初始化工作。例如，打开网络连接或初始化硬件
    def setup(self, **kwargs: int) -> None:     
        pass
    
    # 当行为从非运行状态（Status.SUCCESS或Status.FAILURE）转换到运行状态（Status.RUNNING）时，这个方法会被调用。
    def initialise(self) -> None:
        pass

    # 这是行为的主要执行方法，它在每个行为树的“tick()”中被调用。这个方法应返回一个状态，表示该行为的执行结果（成功、失败或运行中）。
    def update(self) -> py_trees.common.Status:
        target_position = self.blackboard.get("moveTo/target_position")
        
        if target_position:
            if self.tl_api.compare_point_obj(*target_position) or self.tl_api.skip_target(*target_position):
                # 最后路径点不跳点
                if self.blackboard.get("moveTo/path_list") and len(self.blackboard.get("moveTo/path_list")) == 1:
                    print("最后一个路径点不跳")
                    return py_trees.common.Status.FAILURE
                print("跳点")
                if not self.blackboard.get("moveTo/path_list"):
                    print("已无路径点，无需跳点")
                    return py_trees.common.Status.FAILURE 
                path_move=self.blackboard.get("moveTo/path_list").pop(0)
                if self.blackboard.get("moveTo/path_list"):
                    self.blackboard.moveTo.path_list = self.blackboard.get("moveTo/path_list")
                    self.blackboard.set("moveTo/target_position", self.blackboard.moveTo.path_list[0])
                    self.blackboard.set("moveTo/path_list_index", self.blackboard.get("moveTo/path_list_index")+1)

                else:
                    self.blackboard.moveTo.path_list = None
                return py_trees.common.Status.FAILURE
            print("没有跳点")
            return py_trees.common.Status.FAILURE
        print("还没有设置目标点,无需判断物品/npc/采集物卡点")
        return py_trees.common.Status.FAILURE  
        

    # 当行为从运行状态（Status.RUNNING）转换到非运行状态（Status.SUCCESS或Status.FAILURE）时，这个方法会被调用。通常用于进行一些清理工作。
    def terminate(self, new_status: py_trees.common.Status) -> None:
        pass

    # 法在行为树停止执行后被调用，用于释放资源。
    def shutdown(self) -> None:
        pass