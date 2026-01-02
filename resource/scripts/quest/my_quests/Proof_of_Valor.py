import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    # 传送区域
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!='Blackhowl Plains':
        tl_api.teleport('Blackhowl Plains')
        return

    # 判断怪
    def brutal_wolf():
        list = tl_api.get_sorted_list('Brutal Wolf')
        if list and tl_api.target_distance(list[0]) < 2.5:
            return True
        return False
    
    if n == 1:
        point = [-454713.0625, 515104.8125, -48417.0234375]
        list = tl_api.get_sorted_list('Brutal Wolf')
        if not list:
            tl_api.path_move_position(point[0], point[1], point[2], brutal_wolf)
            return

        tl_api.attack_target(list[0])

        tl_api.hit_hatred_monster()    




