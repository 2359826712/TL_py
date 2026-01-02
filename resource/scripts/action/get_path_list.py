import py_trees



class Get_Path_List(py_trees.behaviour.Behaviour):

    def __init__(self,tl_api, name="获取路径表"):
        super(Get_Path_List, self).__init__(name)
        self.tl_api = tl_api
        
        self.blackboard = self.attach_blackboard_client()
        self.blackboard.register_key(key="moveTo/target_position", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/target_position_end", access=py_trees.common.Access.READ)#READ
        self.blackboard.register_key(key="moveTo/path_list", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/wait_time", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/path_list_index", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/path_list_len", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.register_key(key="moveTo/is_back_city", access=py_trees.common.Access.WRITE)#READ
        self.blackboard.set("moveTo/is_back_city",False)
    # 这个方法在行为树开始执行之前被调用，用于进行一些初始化工作。例如，打开网络连接或初始化硬件
    def setup(self, **kwargs: int) -> None:     
        pass
    
    # 当行为从非运行状态（Status.SUCCESS或Status.FAILURE）转换到运行状态（Status.RUNNING）时，这个方法会被调用。
    def initialise(self) -> None:
        pass

    # 这是行为的主要执行方法，它在每个行为树的“tick()”中被调用。这个方法应返回一个状态，表示该行为的执行结果（成功、失败或运行中）。
    def update(self) -> py_trees.common.Status:
        # print(f"self.blackboard.moveTo.target_position_end : {self.blackboard.get("moveTo/target_position_end")}")
        target_position_end = self.blackboard.get("moveTo/target_position_end")
        if target_position_end :
            path_list = self.tl_api.map.API_FindPath(self.tl_api.af_api.api_GetLocalPlayer().m_x, self.tl_api.af_api.api_GetLocalPlayer().m_y, self.tl_api.af_api.api_GetLocalPlayer().m_z,*target_position_end)
        # print(path_list)

            if path_list:
                
                self.blackboard.moveTo.path_list = path_list
                if self.blackboard.moveTo.path_list:
                    print(f"获取路径表成功  {len(path_list)}")
                    self.blackboard.moveTo.path_list_index = 0
                    self.blackboard.moveTo.path_list_len = len(path_list)
                print(f"设置路径目标点成功")
                self.blackboard.moveTo.target_position = self.blackboard.moveTo.path_list[0]
                return py_trees.common.Status.SUCCESS
        print(f"获取路径表失败 随机移动")
        self.tl_api.move_random_point()
        print(f"回城")
        self.blackboard.set("moveTo/is_back_city",True)
        
        return py_trees.common.Status.FAILURE

    # 当行为从运行状态（Status.RUNNING）转换到非运行状态（Status.SUCCESS或Status.FAILURE）时，这个方法会被调用。通常用于进行一些清理工作。
    def terminate(self, new_status: py_trees.common.Status) -> None:
        pass

    # 法在行为树停止执行后被调用，用于释放资源。
    def shutdown(self) -> None:
        pass