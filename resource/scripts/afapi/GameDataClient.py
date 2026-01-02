import time
import msgpack
import struct
import win32event
import multiprocessing.shared_memory as shm
import mss
import numpy as np
import win32gui
import win32api
from paddleocr import PaddleOCR
import os
from datetime import datetime
# from ultralytics import YOLO

SHARED_MEMORY_SIZE = 1024 * 1024 * 100  # 100MB
EVENT_NAME_CPP_RECEIVED = "Global\\EventPythonToCpp"
EVENT_NAME_PY_RECEIVED = "Global\\EventCppToPython"
SHARED_MEMORY_NAME = "Global\\MySharedMemory"

class SExecution:
    def __init__(self, data):
        (
            self.Count,    
            self.MaxCount,
            self.Id,  
            self.IsComplete,     
            self.Describe
        ) = data     


class CTask:
    def __init__(self, data):
        (
            self.m_Name,    
            self.m_Id,
            ExecutionData
        ) = data     
        self.m_ExecutionList = []
        for v in ExecutionData:
            self.m_ExecutionList.append(SExecution(v))

class CItem:
    def __init__(self, data):
        (
            self.m_obj ,
            self.m_id,
            self.m_id2 ,
            self.m_category,  
            self.m_count,     
            self.m_name,
            self.m_level,
            self.m_colour,
            self.m_equipment,
        ) = data

class SEffect:
    def __init__(self, data):
        (
            self.name_utf8,
        ) = data

class SPartyInfo:
    def __init__(self, data):
        (
            self.m_name_utf8,
            self.m_hp,
            self.m_hpMax,
            self.m_mp,
            self.m_mpMax,
            self.m_x,
            self.m_y,
            self.m_z,
            self.m_level,
            self.m_dungeonID,
            self.m_isCaptain,
        ) = data
        

class CActor:
    def __init__(self, data):
        (
            self.m_obj,
            self.m_x,
            self.m_y,
            self.m_z,
            self.m_vx,
            self.m_vy,
            self.m_vz,
            self.m_utf8name,
            self.m_hp,
            self.m_hpMax,
            self.m_mp,
            self.m_mpMax,
            self.m_isMove,#是否在移动
            self.m_isPlayer , #是否是玩家
            self.m_target_invalid , #是否无效
            self.m_level,#等级
            self.m_id , #角色id
            self.m_castID , #施法ID
            self.m_isAnimation,#是否在播放动画
            self.m_statPoints ,#属性点
            self.m_strength , #斗志
            self.m_dexterity ,#中气
            self.m_wisdom ,#智慧
            self.m_perception,#洞察
            self.m_areaName_utf8,#地图区域名称
            self.m_AttackSkillName_utf8,#攻击技能技能名
            self.m_AttackSkillChargeRemainingTime ,#技能蓄力剩余时间
            self.m_weaponIndex,#武器序号
            self.m_hateTarget , #仇恨对象
            self.m_isLocal,#是否是本地玩家
            self.m_stamina,#人物体能
            self.m_isDaytime,#是否是白天
            self.m_abyssPoint,#深渊点数
            self.m_PartyDungeonPoint,#副本点数
            self.m_ContractPoint,#委托卷数量
            m_Effects#效果列表
        ) = data
        self.m_Effects = []
        for v in m_Effects:
            self.m_Effects.append(SEffect(v))

# type:
# 和平 ： 1
# 合作：  3
# 公会 ： 2
# 阵营战： 0
# 纷争：  4
# 巨鸟：  5 
class CSchedule:
    def __init__(self, data):
        (
            self.name,    
            self.description,
            self.type,  
        ) = data    

class CQuickSlot:
    def __init__(self, data):
        (
            self.m_Name,    #技能名
            self.m_cooling_time, #//冷却时间(秒)
            self.m_index,   #快捷栏序号
            self.m_bright,     #快捷栏是否是明亮的状态
            self.m_CoolingTime,
            self.m_Resources ,
            self.m_Distance
        ) = data

def check_file_exists(directory, filename):
    # 拼接成完整的文件路径
    file_path = os.path.join(directory, filename)
    # 判断文件是否存在
    return os.path.isfile(file_path)


class GameDataClient:
    def __init__(self):
        # 打开共享内存
        try:
            self.existing_shm = shm.SharedMemory(name=SHARED_MEMORY_NAME)
            self.shm_buf = self.existing_shm.buf
        except Exception as e:
            raise RuntimeError(f"Failed to open shared memory: {e}")
        
        # 打开事件
        try:
            self.cpp_received_event = win32event.OpenEvent(win32event.EVENT_ALL_ACCESS, False, EVENT_NAME_CPP_RECEIVED)
            self.py_received_event = win32event.OpenEvent(win32event.EVENT_ALL_ACCESS, False, EVENT_NAME_PY_RECEIVED)
            win32event.ResetEvent(self.cpp_received_event)
            win32event.ResetEvent(self.py_received_event)
        except Exception as e:
            self.existing_shm.close()
            raise RuntimeError(f"Failed to open events: {e}")

        self.m_resource_path = os.getcwd() + "\\resource\\"

        # 初始化OCR
        # Paddleocr supports Chinese, English, French, German, Korean and Japanese
        # You can set the parameter `lang` as `ch`, `en`, `french`, `german`, `korean`, `japan`
        # to switch the language model in order

        # 设置识别模型路径和分类模型路径
        rec_model_dir = self.m_resource_path + 'ch_PP-OCRv4_rec_infer'
        cls_model_dir = self.m_resource_path + 'ch_ppocr_mobile_v2.0_cls_infer'
        det_model_dir = self.m_resource_path + 'ch_PP-OCRv4_det_infer'
        self.ocr = PaddleOCR(use_angle_cls=True , lang='ch' , rec_model_dir=rec_model_dir, cls_model_dir=cls_model_dir, det_model_dir=det_model_dir)
        # if check_file_exists(self.m_resource_path , "ui_best.pt"):
        #     self.ui_model = YOLO(self.m_resource_path + "ui_best.pt")  # load a custom model
        # else:
        #     self.ui_model = None

    
    def send_request(self, request_type, *params):
        data = [int(request_type)] + list(params)
        packed_data = msgpack.packb(data)
        data_size = len(packed_data)
        
        # 写入数据大小（4字节）和序列化后的参数
        self.shm_buf[:4] = struct.pack('I', data_size)
        self.shm_buf[4:4 + data_size] = packed_data
        
        # 通知C++程序参数已准备好
        win32event.SetEvent(self.cpp_received_event)
        
        # 等待结果准备好事件
        win32event.WaitForSingleObject(self.py_received_event, -1)
        
        # 读取结果大小
        result_size = struct.unpack('I', self.shm_buf[:4])[0]
        packed_result = self.shm_buf[4:4 + result_size]
        
        # 解包结果并进行异常处理
        try:
            result = msgpack.unpackb(packed_result)
        except Exception as e:
            raise RuntimeError(f"Failed to unpack result: {e}")
        
        return result
    
    #获得周围对象
    def api_getRangeActors(self):
        response_params = self.send_request(10037)
        objects = []
        if len(response_params) > 1:
            for obj_data in response_params[1]:
                    actor = CActor(obj_data)
                    objects.append(actor)
        else:
            return None
        return objects

    def close(self):
        self.existing_shm.close()
    
    #按住指定的虚拟键码
    def api_KeyDown(self , vk_code):
        self.send_request(10035 , int(vk_code))

    #按下指定的虚拟键码
    def api_KeyPress(self , vk_code):
        self.send_request(10033 , int(vk_code))

    #把鼠标移动到目的点(x, y)
    def api_MoveTo(self , x , y):
        self.send_request(10032 , int(x) , int(y))

    #把鼠标移动到目的范围内的任意一点
    def api_MoveToEx(self , x , y , w , h):
        self.send_request(10031 , int(x) , int(y) , int(w) , int(h))

    #按下鼠标右键
    def api_RightClick(self):
        self.send_request(10030)

    #按下鼠标左键
    def api_LeftClick(self):
        self.send_request(10029)

    #滚轮向下滚
    def api_WheelDown(self):
        self.send_request(10028)
    
    #查找符合类名或者标题名的顶层可见窗口
    #className 与 titleName 支持模糊查找
    def api_FindWindow(self , className , titleName):
        response_params = self.send_request(10026 , className , titleName)
        if len(response_params) > 1:
            return response_params[1]
        else:
            return None

    #滚轮向上滚
    def api_WheelUp(self):
        self.send_request(10027)
    #ai查找指定区域内的图片
    def api_AiFindPicEx(self , x1, y1, x2, y2, pic_name,sim, dir):
        response_params = self.send_request(10025 , x1, y1, x2, y2, pic_name,sim, dir)
        if response_params[1]:
            return response_params[1]
        return None
    #获得本地玩家
    def api_GetLocalPlayer(self):
        response_params = self.send_request(10024)
        if len(response_params) > 1:
            return CActor(response_params[1])
        else:
            return None
    
    #选择对象
    def api_SelectObject(self , id):
        response_params = self.send_request(10016 , id)
        return response_params

    #转向
    def api_FacingCoordinates(self , x , y , z):
        response_params = self.send_request(10015 , float(x) , float(y) , float(z))

    #获取背包
    def api_get_inventory(self):
        response_params = self.send_request(10014)
        objects = []
        if len(response_params) > 1:
            for obj_data in response_params[1]:
                    actor = CItem(obj_data)
                    objects.append(actor)
        else:
            return None
        return objects
    #获取队伍信息
    def api_get_Party_info(self):
        response_params = self.send_request(10036)
        objects = []
        if len(response_params) > 1:
            for obj_data in response_params[1]:
                    actor = SPartyInfo(obj_data)
                    objects.append(actor)
        else:
            return None
        return objects
    #取指定任务
    # type:0代表冒险和探查，1代表委托
    def api_GetTasks(self, type):
        response_params = self.send_request(10018 , type)
        objects = []

        if type == 0:
            TaskAdventureExploration = []
            for obj_data in response_params[1]:
                item = CTask(obj_data)
                TaskAdventureExploration.append(item)
            return TaskAdventureExploration
        
        if type == 1:
            TaskDelegation = []
            for obj_data in response_params[1]:
                    item = CTask(obj_data)
                    TaskDelegation.append(item)
            return TaskDelegation
        
        return []

    #任务是否完成
    def api_TaskIsComplete(self , id):
        response_params = self.send_request(10017 , id)
        if len(response_params) < 2:
            return []
        return response_params[1]
    
    #传送点是否开通
    def api_IsTeleportPointOpen(self , id):
        response_params = self.send_request(10019 , id)
        return response_params[1]
    
    #角色移动至坐标
    def api_ActorMoveTo(self , x , y , z):
        response_params = self.send_request(10039 , x , y ,z)
    
    #是否在地牢中
    def api_IsDungeon(self ):
        response_params = self.send_request(10040)
        return response_params[1]
    
    # 获取正在进行日程表
    def api_GetOngoingSchedule(self):
        response_params = self.send_request(10020)
        if response_params[1] == None:
            return []
        ret = []
        for obj_data in response_params[1]:
            item = CSchedule(obj_data)
            ret.append(item)
        return ret
    
    #获得货币
    # type:0代表金币
    def api_GetCurrency(self , type):
        response_params = self.send_request(10021 , type)
        return response_params[1]
    
    #修改背包物品位置
    def api_ChangedItemPosition(self , id , index):
        response_params = self.send_request(10022 , id , index)
        return response_params[1]
    
    # 遍历快捷栏
    def api_GetQuickSlots(self):
        response_params = self.send_request(10023)
        if response_params[1] == None:
            return []
        ret = []
        for obj_data in response_params[1]:
            item = CQuickSlot(obj_data)
            ret.append(item)
        return ret
    """
    该函数用于捕获屏幕指定区域的截图。
    
    参数:
        left (int): 截图区域左上角的 x 坐标。
        top (int): 截图区域左上角的 y 坐标。
        width (int): 截图区域的宽度。
        height (int): 截图区域的高度。
    
    返回:
        numpy.ndarray: 包含截图数据的 NumPy 数组。
    """
    def api_capture_screen_region(self , left, top, width, height):
        monitor = {'top': top, 'left': left, 'width': width, 'height': height}
        with mss.mss() as sct:
            # Capture the specified region of the screen
            img = sct.grab(monitor)
            # Convert the screenshot to a NumPy array
            screenshot_array = np.array(img)      
            return screenshot_array
    def api_window_point_to_screen_point(self , hwnd, client_x, client_y):
        """
        将窗口客户区的坐标转换为屏幕坐标
        :param hwnd: 窗口句柄
        :param client_x: 客户区 x 坐标
        :param client_y: 客户区 y 坐标
        :return: 屏幕坐标 screen_x, screen_y
        """
        x , y = win32gui.ClientToScreen(hwnd , (client_x, client_y))
        return x , y
        
    def api_ocr(self , img_data):
        return self.ocr.ocr(img_data, cls=True)
    
    #鼠标动作模拟真实操作,带移动轨迹,以及点击延时随机.
    # enable 整形数: 0 关闭模拟
    #            1 开启模拟(直线模拟)
    #            2 开启模拟(随机曲线,更接近真实)
    #            3 开启模拟(小弧度曲线,弧度随机)
    #            4 开启模拟(大弧度曲线,弧度随机)

    # mousedelay 整形数: 单位是毫秒. 表示在模拟鼠标移动轨迹时,每移动一次的时间间隔.这个值越大,鼠标移动越慢. 必须大于0,否则会失败.

    # Mousestep 整形数: 表示在模拟鼠标移动轨迹时,每移动一次的距离. 这个值越大，鼠标移动越快速.
    def api_EnableRealMouse(self , enable , mousedelay , mousestep):
        response_params = self.send_request(10041 , enable , mousedelay , mousestep)

    # #yolo11预测
    # def api_yolo_predicted(self , img_data):
    #     if self.ui_model:
    #         return self.ui_model.model(img_data)  # predict on an image
    #     else:
    #         return None

    # ue全局对象是否初始化完成
    def api_IsUE4ObjectInitializedSuccess(self):
        response_params = self.send_request(10042)
        return response_params[1] == 1

# # 示例使用
# if __name__ == "__main__":
#     current_file_path = os.getcwd()
#     print(current_file_path)
#     client = GameDataClient()
#     client.api_MoveTo(200 , 200)

#     while True:
#         try:
#             # # client.api_SelectObject(223374)
#             # result = client.api_get_inventory()
#             # result = client.api_getRangeActors()
#             # # for actor in result:
#             # #     print(f"{actor.m_utf8name} | {hex(actor.m_obj)} | id: {actor.m_isPlayer}")

#             # result = client.api_TaskIsComplete(16100711810670229531)

#             # # client.api_ChangedItemPosition(0x201b8a698043f47d , 1)
#             # client.api_GetTasks(1)
#             # client.api_IsDungeon()
#             # result = client.api_get_Party_info()
  
#             # result = client.api_IsTeleportPointOpen(0x15523830245EC6EB)
#             # result = client.api_GetQuickSlots()
#             # for actor in result:
#             #     print(f"{actor.m_Name} | {actor.m_bright}")

#         # 获取当前时间
#             current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#             # player = client.api_GetLocalPlayer()
#             # # # # print(current_time)
#             # print(f"{player.m_utf8name} | {player.m_x} , {player.m_y} , {player.m_z}")
#             # client.api_FacingCoordinates(-262558.0 , 615032.0625 , -42821.80078125)
#             client.api_IsUE4ObjectInitializedSuccess()
#             time.sleep(0.2)
#         except Exception as e:
#             print(f"An error occurred: {e}")
#         finally:
#             pass