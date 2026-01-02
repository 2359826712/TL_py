import py_trees



class Jump(py_trees.behaviour.Behaviour):

    def __init__(self, tl_api,name="增加跳跃次数"):
        super(Jump, self).__init__(name)
        self.tl_api = tl_api
        self.blackboard = self.attach_blackboard_client()
        self.blackboard.register_key(key="moveTo/jump_number", access=py_trees.common.Access.WRITE)
        # self.blackboard.moveTo.target_position=None
        
        self.blackboard.register_key(key="moveTo/jump_number", access=py_trees.common.Access.READ)#READ
    # 这个方法在行为树开始执行之前被调用，用于进行一些初始化工作。例如，打开网络连接或初始化硬件
    def setup(self, **kwargs: int) -> None:     
        pass
    
    # 当行为从非运行状态（Status.SUCCESS或Status.FAILURE）转换到运行状态（Status.RUNNING）时，这个方法会被调用。
    def initialise(self) -> None:
        pass

    # 这是行为的主要执行方法，它在每个行为树的“tick()”中被调用。这个方法应返回一个状态，表示该行为的执行结果（成功、失败或运行中）。
    def update(self) -> py_trees.common.Status:
        self.tl_api.click_keyboard("space")
        self.blackboard.moveTo.jump_number+=1
        return py_trees.common.Status.FAILURE
        

    # 当行为从运行状态（Status.RUNNING）转换到非运行状态（Status.SUCCESS或Status.FAILURE）时，这个方法会被调用。通常用于进行一些清理工作。
    def terminate(self, new_status: py_trees.common.Status) -> None:
        pass

    # 法在行为树停止执行后被调用，用于释放资源。
    def shutdown(self) -> None:
        pass