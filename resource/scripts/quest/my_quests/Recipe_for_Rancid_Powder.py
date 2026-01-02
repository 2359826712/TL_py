import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Golden Rye Pastures":
        tl_api.teleport("Golden Rye Pastures")
        return

    if n == 1:
        # 攻击Violent Harvester
        # 拾取Decomposed Heart
        lis = tl_api.get_sorted_list("Violent Harvester")
        if lis:
            tl_api.attack_target(lis[0])
            time.sleep(1)

    if n == 2:
        # 攻击Wasp
        # 拾取Poison Stinger
        lis = tl_api.get_sorted_list("Wasp")
        if lis:
            tl_api.attack_target(lis[0])
            time.sleep(1)

    if n == 3:
        # 攻击Scarab
        # 拾取Contaminated Horn
        lis = tl_api.get_sorted_list("Scarab")
        if lis:
            tl_api.attack_target(lis[0])
            time.sleep(1)
