import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Queen Bellandir Luring Device】---{n}")
    list = tl_api.get_active_list()
    if list:
        tl_api.move_position(-230649.421875, 571487.9375, -44663.5078125)
        tl_api.path_move_position(-238691.640625, 582287.375, -44767.83984375)
        return

    # 传送
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!='Moonlight Desert':
        tl_api.teleport('Moonlight Desert')
        time.sleep(1)
        return

    if n==1:
        point=[-172229,555854,-41300]

        tl_api.path_move_position(*point)

        print('===对话Josephine===')
        tl_api.hit_hatred_monster()
        tl_api.active_npc("Josephine")
        if tl_api.find_text("Talk",1):
            time.sleep(1)
            tl_api.clear_chat(12)


    if n==2:
        tl_api.set_game_window()
        point=[-172229,555854,-41300]

        # tl_api.path_move_position(plist[0].x,plist[0].y,plist[0].z)v

        npc=tl_api.get_sorted_list('Queen Bellandir Luring Device')
        if not npc:
            tl_api.path_move_position(*point)
            return

        tl_api.hit_hatred_monster()

        if not tl_api.find_text('Investigate'):
            print('不在页面')
            tl_api.active_npc('Queen Bellandir Luring Device')
            tl_api.clear_chat(2)

        if tl_api.find_text('Investigate'):
            print('在页面')

            if tl_api.find_text("This is the Queen Bellandir Luring Device made by"):
                print('===交互1===')
            tl_api.mouse_down_up(880, 530, click_sleep=3)
            time.sleep(1)

            if tl_api.find_text("The safety device has been released."):
                print('===交互2===')
                tl_api.mouse_down_up(850, 330, click_sleep=3)
                time.sleep(1)

            if tl_api.find_text("After turning the opening mechanism, the inside fills with"):
                print('===交互3===')
                tl_api.mouse_down_up(817, 502, click_sleep=3)
                time.sleep(1)
            
            print('===退出===')
            tl_api.click_keyboard('esc')

    if n==3:
        point=[-172229,555854,-41300]

        while tl_api.find_text('Investigate'):
            tl_api.click_keyboard('esc')

        tl_api.hit_hatred_monster()

        npc=tl_api.get_sorted_list('Queen Bellandir Luring Device')
        if not npc:
            tl_api.path_move_position(*point)
            return
        
        print('===对话Josephine===')
        tl_api.active_npc('Josephine')
        tl_api.find_text("Talk",1)
        time.sleep(1)
        tl_api.clear_animation('f')



