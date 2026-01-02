import py_trees
from tlapi.tlapi import TLApi
import math
import time

class Path_Move(py_trees.behaviour.Behaviour):

    def __init__(self, tl_api:TLApi,name="移动至目标点"):
        super(Path_Move, self).__init__(name)
        self.tl_api = tl_api
        self.point_time = time.time()
        self.blackboard = self.attach_blackboard_client()
        self.blackboard.register_key(key="moveTo/path_list", access=py_trees.common.Access.READ)
        self.blackboard.register_key(key="moveTo/path_list", access=py_trees.common.Access.WRITE)
        self.blackboard.register_key(key="moveTo/path_list_index", access=py_trees.common.Access.READ)
        self.blackboard.register_key(key="moveTo/path_list_index", access=py_trees.common.Access.WRITE)
        self.blackboard.register_key(key="moveTo/path_list_len", access=py_trees.common.Access.READ)
        # self.blackboard.register_key(key="moveTo/path_list_len", access=py_trees.common.Access.WRITE)
        self.blackboard.register_key(key="moveTo/target_position", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/target_position", access=py_trees.common.Access.READ)#READ
    # 这个方法在行为树开始执行之前被调用，用于进行一些初始化工作。例如，打开网络连接或初始化硬件
    def setup(self, **kwargs: int) -> None:     
        pass
    
    # 当行为从非运行状态（Status.SUCCESS或Status.FAILURE）转换到运行状态（Status.RUNNING）时，这个方法会被调用。
    def initialise(self) -> None:
        pass

    # 这是行为的主要执行方法，它在每个行为树的“tick()”中被调用。这个方法应返回一个状态，表示该行为的执行结果（成功、失败或运行中）。
    def update(self) -> py_trees.common.Status:
        if not self.blackboard.get("moveTo/target_position"):
            print("没有")
            return py_trees.common.Status.FAILURE
        target_position = self.blackboard.get("moveTo/target_position")
        print("面向路径目标点")
        self.tl_api.af_api.api_FacingCoordinates(target_position[0],target_position[1],self.tl_api.af_api.api_GetLocalPlayer().m_z)
        print("移动到路径目标点")
        if not self.tl_api.af_api.api_GetLocalPlayer().m_isMove:
            print("点击斜杠")
            self.tl_api.click_keyboard("/")

        if self.blackboard.get("moveTo/path_list_len") > 20 and not self.tl_api.in_dungeon():
            if self.blackboard.get("moveTo/path_list_index") > 3 and self.blackboard.get("moveTo/path_list_index") < self.blackboard.get("moveTo/path_list_len") - 3 :
                if not self.tl_api.is_animal_morphology() and self.tl_api.af_api.api_GetLocalPlayer().m_stamina > 50:
                    self.tl_api.click_keyboard("shift")
            if self.blackboard.get("moveTo/path_list_index") >= self.blackboard.get("moveTo/path_list_len") - 3:
                if self.tl_api.is_animal_morphology():
                    self.tl_api.click_keyboard("shift")
        position = self.blackboard.get("moveTo/target_position")
        if position:
            print(f"距离：{self.tl_api.point_distance(*position,n=3)}")
            if self.tl_api.point_distance(*position,n=3) < 200:
                self.point_time = time.time()
                print("到达路径目标点")
                # if self.tl_api.af_api.api_GetLocalPlayer().m_isMove:
                #     self.tl_api.click_keyboard("w")
                print(len(self.blackboard.get("moveTo/path_list")))
                path_move=self.blackboard.get("moveTo/path_list").pop(0)
                if len(self.blackboard.get("moveTo/path_list"))>0:
                    print("还有路径目标点")
                    self.blackboard.moveTo.path_list = self.blackboard.get("moveTo/path_list")
                    print(*self.blackboard.moveTo.path_list[0])
                    print(len(self.blackboard.get("moveTo/path_list")))
                    self.blackboard.moveTo.target_position = self.blackboard.moveTo.path_list[0]
                    self.blackboard.set("moveTo/path_list_index",self.blackboard.get("moveTo/path_list_index")+1)
                else:
                    self.blackboard.moveTo.path_list = None
                return py_trees.common.Status.SUCCESS
            if time.time() - self.point_time > 20:
                if self.blackboard.get("moveTo/path_list_index") < self.blackboard.get("moveTo/path_list_len")-1 and self.tl_api.compare_point_obj(*self.blackboard.get("moveTo/target_position")):
                    path_move=self.blackboard.get("moveTo/path_list").pop(0)
                    self.blackboard.moveTo.path_list = self.blackboard.get("moveTo/path_list")
                    self.blackboard.moveTo.target_position = self.blackboard.moveTo.path_list[0]
                    self.blackboard.set("moveTo/path_list_index",self.blackboard.get("moveTo/path_list_index")+1)
                    self.point_time = time.time()
                    return py_trees.common.Status.SUCCESS
            return py_trees.common.Status.RUNNING
        return py_trees.common.Status.FAILURE

        

            
        # if self.blackboard.moveTo.target_position:
        #     print(f"设置成功目标点  self.blackboard.moveTo.target_position")
        #     return py_trees.common.Status.SUCCESS
        # print("目标点未设置成功  self.blackboard.moveTo.target_position")
        # return py_trees.common.Status.FAILURE

    # 当行为从运行状态（Status.RUNNING）转换到非运行状态（Status.SUCCESS或Status.FAILURE）时，这个方法会被调用。通常用于进行一些清理工作。
    def terminate(self, new_status: py_trees.common.Status) -> None:
        pass

    # 法在行为树停止执行后被调用，用于释放资源。
    def shutdown(self) -> None:
        pass