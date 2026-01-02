    while True:
        tree = py_trees.trees.BehaviourTree(Path_Move(point))
        try :
            tree.tick()
        except Exception as e:
            print(e)
            break