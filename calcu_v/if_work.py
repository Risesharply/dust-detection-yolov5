
"""
TSYDD
"""
import torch
from refine.Tracker import Tracker

class IF_Work:
    def __init__(self, max_age=15, n_init=3):

        # tracker maintain a list contains(self.tracks) for each Track object
        self.tracker = Tracker(max_age=max_age, n_init=n_init)

    def calculate_v(self, pred, update_class_id):
        # 输入：pred为该帧图像的检测结果,update_class_id为追踪的类别
        # 输出：refine_pred
        # 挑选dust_det
        loader_det = []
        dust_indices = []

        # 根据给定的类别标签选择目标信息进行运动轨迹跟踪
        for row in enumerate(pred):
            if row[-1] == update_class_id:
                loader_det.append(row[:4].tolist())

        # 使用loader_det更新轨迹

        print('loader_dets:',loader_det)
        self.tracker.predict()

        #仍使用tracker.update更新轨迹，但此时需要返回所有loader轨迹得出的作业状态：work or unwork

        #再写一个函数
        remove_indices = self.tracker.v_update(loader_det)


        return refine_pred


    def clear_tracker(self):
        print('tracker clear')
        self.tracker.clear()



