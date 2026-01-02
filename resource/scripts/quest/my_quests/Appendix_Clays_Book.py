import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    # print(f"附录任务：【Appendix ▶ Clay's Book】---{n}")

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Moonlight Desert"):
        tl_api.teleport("Moonlight Desert")
        return

    if n==1:
        if not tl_api.get_sorted_list("Josephine") and not tl_api.get_sorted_list("Waypoint"):
            tl_api.teleport("Moonlight Desert")
            return

        point=[-172118,555778,-41300]


        tl_api.path_move_position(*point)

        print('===对话Josephine===')
        tl_api.hit_hatred_monster()
        tl_api.active_npc('Josephine')
        time.sleep(1)
        tl_api.clear_animation('f')

    if n==2:
        point=[-172118,555778,-41300]

        tl_api.path_move_position(*point)
        print("===交互Clay's Book: Demonic Beasts===")
        tl_api.hit_hatred_monster()

        tl_api.active_npc("Clay's Book: Demonic Beasts")
        time.sleep(1)
        tl_api.clear_animation('f')

    if n==3:
        point=[-171872.78125, 555808.1875, -41299.765625]

        tl_api.path_move_position(*point)

        print("===交互Clay's Book: Toxin Research===")
        tl_api.hit_hatred_monster()

        tl_api.active_npc("Clay's Book: Toxin Research")
        time.sleep(1)
        tl_api.clear_animation('f')
