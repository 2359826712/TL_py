import py_trees
# from tlapi.tlapi import TLApi
from action.path_move_target import Path_Move_Target
from functools import partial
import time

class Path_Move_Position(py_trees.behaviour.Behaviour):

    def __init__(self,tl_api,point_list, callback = None, morph = True,name = "路径移动"):
        super(Path_Move_Position, self).__init__(name)
        self.tl_api = tl_api
        # print(callable(self.tl_api))
        self.point_list = point_list
        self.callback = callback
        # print("11111111",self.callback)
        self.morph = morph
        self.tree_created = False
        self.blackboard = self.attach_blackboard_client()
        self.blackboard.register_key(key="moveTo/target_position_end", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.set("moveTo/target_position_end", point_list)
        self.blackboard.register_key(key="moveTo/target_position_end", access=py_trees.common.Access.READ)
        self.blackboard.register_key(key="whether_death", access=py_trees.common.Access.WRITE)#READ

    
    # 这个方法在行为树开始执行之前被调用，用于进行一些初始化工作。例如，打开网络连接或初始化硬件
    def setup(self, **kwargs: int) -> None:     
        pass
    
    # 当行为从非运行状态（Status.SUCCESS或Status.FAILURE）转换到运行状态（Status.RUNNING）时，这个方法会被调用。
    def initialise(self) -> None:
        pass

    # 这是行为的主要执行方法，它在每个行为树的“tick()”中被调用。这个方法应返回一个状态，表示该行为的执行结果（成功、失败或运行中）。
    def update(self) -> py_trees.common.Status:
        if self.tl_api.point_distance(*self.blackboard.get("moveTo/target_position_end")) < 200:
            print("到达终点")
            if self.tl_api.af_api.api_GetLocalPlayer().m_isMove:
                self.tl_api.click_keyboard("w")
            return py_trees.common.Status.SUCCESS
        if callable(self.callback) == True:
            if self.callback() == True:
                print("移动结束callback")
                self.tl_api.click_keyboard("w")
                return py_trees.common.Status.SUCCESS
        if self.tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            print('剧情中不移动...')
            return py_trees.common.Status.RUNNING
        if self.tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
            print("玩家已死亡")
            self.blackboard.set("whether_death",True)
            return py_trees.common.Status.RUNNING
        if not self.tree_created:
            path_move = Path_Move_Target(self.tl_api,self.point_list,self.callback,self.morph)
            self.tree =  py_trees.trees.BehaviourTree(path_move)
            self.tree_created = True
        self.tree.tick()  # 调用子行为树的 tick 方法
        return py_trees.common.Status.RUNNING
        # if path_move.status == py_trees.common.Status.SUCCESS:
        #     return py_trees.common.Status.SUCCESS
        # elif path_move.status == py_trees.common.Status.RUNNING:
        #     return py_trees.common.Status.RUNNING
        # else:
        #     return py_trees.common.Status.FAILURE

    # 当行为从运行状态（Status.RUNNING）转换到非运行状态（Status.SUCCESS或Status.FAILURE）时，这个方法会被调用。通常用于进行一些清理工作。
    def terminate(self, new_status: py_trees.common.Status) -> None:
        pass

    # 法在行为树停止执行后被调用，用于释放资源。
    def shutdown(self) -> None:
        pass