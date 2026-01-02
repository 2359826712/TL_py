import py_trees
from tlapi.tlapi import TLApi
import time



class Teleport(py_trees.behaviour.Behaviour):

    def __init__(self,tl_api:TLApi, name="回城"):
        super(Teleport, self).__init__(name)
        self.tl_api=tl_api
        self.current_x = tl_api.af_api.api_GetLocalPlayer().m_x
        self.main_city = ["Kastleton","Starlight Observatory Ruins","Vienta Village","Stonegard Castle","Sanctuary Oasis","Canina Village","Purelight Tower","Purelight Tower 1F", "Purelight Tower 2F"]
        self.blackboard = self.attach_blackboard_client()
        self.blackboard.register_key(key="moveTo/jump_number", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.set("moveTo/jump_number", 0)
        self.blackboard.register_key(key="moveTo/jump_number", access=py_trees.common.Access.READ)#READ
        self.blackboard.register_key(key="moveTo/target_position_end", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/path_list", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/target_position", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/wait_time", access=py_trees.common.Access.WRITE)#READ
        self.start_time = time.time()
        self.blackboard.register_key(key="moveTo/wait_time", access=py_trees.common.Access.READ)#READ
        self.blackboard.register_key(key="moveTo/is_back_city", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.set("moveTo/is_back_city", False)
        self.blackboard.register_key(key="moveTo/is_back_city", access=py_trees.common.Access.READ)#READ
    # 这个方法在行为树开始执行之前被调用，用于进行一些初始化工作。例如，打开网络连接或初始化硬件
    def setup(self, **kwargs: int) -> None:     
        pass
    
    # 当行为从非运行状态（Status.SUCCESS或Status.FAILURE）转换到运行状态（Status.RUNNING）时，这个方法会被调用。
    def initialise(self) -> None:
        pass

    # 这是行为的主要执行方法，它在每个行为树的“tick()”中被调用。这个方法应返回一个状态，表示该行为的执行结果（成功、失败或运行中）。
    def update(self) -> py_trees.common.Status:
        def waypoint():
            list = self.tl_api.get_sorted_list('Waypoint')
            if list and self.tl_api.point_distance(list[0].m_x, list[0].m_y, list[0].m_z, n=3) < 5000:
                return True
            return False
        if self.blackboard.get("moveTo/jump_number") >= 4 or self.blackboard.get("moveTo/is_back_city"):
            self.blackboard.moveTo.jump_number = 0
            # self.blackboard.moveTo.target_position_end=None
            self.blackboard.set("moveTo/path_list",None)
            self.blackboard.moveTo.target_position=None
            if self.tl_api.af_api.api_GetLocalPlayer().m_isMove:
                self.tl_api.click_keyboard('w')
                time.sleep(0.2)
            if self.tl_api.af_api.api_GetLocalPlayer().m_castID == 0:
                # self.blackboard.moveTo.wait = 10
                if self.tl_api.find_png("teleport\\Accept.bmp"):
                    self.tl_api.click_keyboard('y')
                    time.sleep(0.2)
                else:
                    self.tl_api.click_keyboard('b')
                    time.sleep(0.5)
            
            # if self.start_time == 0:  
                return py_trees.common.Status.RUNNING
             
            if time.time() - self.start_time >= 20:
                print("传送超时")
                return py_trees.common.Status.FAILURE
            if self.tl_api.af_api.api_GetLocalPlayer().m_x != self.current_x and waypoint():
                print("传送成功")
                self.blackboard.set("moveTo/is_back_city",False)
                return py_trees.common.Status.FAILURE
            return py_trees.common.Status.RUNNING
        return py_trees.common.Status.FAILURE
    
             
            # elapsed_time = current_time - self.start_time  
            # print(111111111111111)
            # print(elapsed_time)
    
            # if elapsed_time >= self.blackboard.get("moveTo/wait_time"): 
            #     # 等待时间已到，返回成功状态  
            #     return py_trees.common.Status.FAILURE 
            # elif self.tl_api.af_api.api_GetLocalPlayer().m_utf8AreaName in self.main_city:
            #     return py_trees.common.Status.SUCCESS 
            # else:  
            #     print("运行中。。。。。。。。。。")
            #     # 还在等待中，返回运行状态  
            #     return py_trees.common.Status.RUNNING  


    # 当行为从运行状态（Status.RUNNING）转换到非运行状态（Status.SUCCESS或Status.FAILURE）时，这个方法会被调用。通常用于进行一些清理工作。
    def terminate(self, new_status: py_trees.common.Status) -> None:
        pass

    # 法在行为树停止执行后被调用，用于释放资源。
    def shutdown(self) -> None:
        pass