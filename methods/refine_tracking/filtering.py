

import torch

#定义每个摄像头对应的TSYDD

#针对每帧图像的pred应用每个TSYDD
def refine_box(nds,pred, update_class_id):
    #输入：feed_type为该摄像头名称 pred为该帧图像的检测结果,该函数对feed_type摄像头进行轨迹追踪
    #输出：refine_pred

    #挑选dust_det
    dust_det = []
    dust_indices = []

    # 根据给定的类别标签选择目标信息进行运动轨迹跟踪
    for i, row in enumerate(pred):
        if row[-1] == update_class_id:
            dust_indices.append(i)
            dust_det.append(row[:4].tolist())

    # 使用GIoU_Tracker对选定的目标进行运动轨迹跟踪
    indices_to_remove = nds.update(dust_det)
    indices = []
    # 根据跟踪结果选择需要删除的目标行的索引
    for i in indices_to_remove:
        indices.append(dust_indices[i])

    # 使用掩码张量删除指定索引的行
    mask = torch.ones(pred.size(0), dtype=torch.bool)
    mask[indices] = False
    refine_pred = pred[mask]

    return refine_pred
