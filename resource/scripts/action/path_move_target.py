import py_trees
import action
def Path_Move_Target(tl_api,point_list, callback, morph):

    move_path_point = py_trees.composites.Sequence(name = "移动至路径点", memory=True)
    move_path_point.add_children([action.Path_Move(tl_api)]),

    get_path_list = py_trees.composites.Selector(name = "获取路径点", memory=False)
    get_path_list.add_children([action.Get_Path_List(tl_api)])

    lag_point = py_trees.composites.Sequence(name = "移动过程中有无卡点,并跳跃", memory=True)
    lag_point.add_children([action.Lag_Point(tl_api),action.Jump(tl_api)])

    jump_number = py_trees.composites.Sequence(name = "判断回城", memory=True)
    jump_number.add_children([action.Teleport(tl_api)])

    path_move_list = py_trees.composites.Selector(name = "路径移动", memory=False)
    path_move_list.add_children([jump_number,lag_point,move_path_point,get_path_list])

    return path_move_list