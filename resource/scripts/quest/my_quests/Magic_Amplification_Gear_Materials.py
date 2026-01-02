import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Magic Amplification Gear Materials】---{n}")


    def attack(name,num,mode):
        # tar=['Armadillo']
        for i in range(num):
            obj=tl_api.get_sorted_list(name)[0]
            if mode==0:
                # 正常攻击
                tl_api.attack_target(obj)
            elif mode==1:
                # 攻击到残血
                tl_api.attack_target(obj,health=0.3)
                return obj

    if n==1:
        point=[-169076,559700,-41319]

        # 传送
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!='Moonlight Desert':
            tl_api.teleport("Moonlight Desert")
            time.sleep(1)
            return

        # 属性加点--中气
        tl_api.add_attribute_points(3)

        tl_api.path_move_position(*point)

        abc=[
            [-169972,560044,-41308], # 夹子1
            [-169032,562221,-41252], # 夹子2
        ]
        xyz=tl_api.format_point(abc)
        index=0

        print('===开始行动===')
        while True:
            if tl_api.is_game_disconnected():
                return

            if tl_api.af_api.api_GetLocalPlayer().m_hp<1:
                break

            # 移动
            print('===移动===')
            tl_api.path_move_position(xyz[index].x,xyz[index].y,xyz[index].z)

            # 布置陷阱
            print('===布置陷阱===')
            jiazi=tl_api.get_sorted_list('Poison Trap')[0]
            tl_api.hit_hatred_monster()

            tl_api.active_npc('Poison Trap')
            time.sleep(2)

            # 引诱Armadillo,先打到残血在引诱
            print('===引诱===')
            obj=attack('Armadillo',1,1)

            # 返回夹子
            print('===返回夹子===')
            tl_api.path_move_position(jiazi.m_x,jiazi.m_y,jiazi.m_z)
            tl_api.active_npc('Poison Trap')
            tl_api.click_keyboard('/',1,1)
            time.sleep(0.8)
            tl_api.click_keyboard('/',2,1)

            # time.sleep(2)

            # 击杀
            print(f'===击杀==={obj.m_id}')
            tl_api.attack_target(obj)
            tl_api.hit_hatred_monster()

            # 坐标更新
            if index==len(xyz)-1:
                index=0
            else:
                index=index+1

            # 判断任务结束
            if tl_api.GetTaskByID("Magic Amplification Gear Materials",0):
                print('任务完成！结束')
                return





