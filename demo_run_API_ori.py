import cv2
import yolov5_det
import torch
import os

import detect_with_API_ori
from TSYDD import *
#处理多个视频
'''
video_folder_path = 'D:/video/11_21_NDS/all_clip'
video_det_path ='D:/video/11_21_NDS/yolov5_imp/'
weights_path = 'weights/ghostAtten1/best.pt'
txt_path = 'D:/video/11_21_NDS/yolov5_imp/Num_imp.txt'
'''
video_folder_path = 'D:/video/11_21_NDS/all_clip/add_d'
video_det_path ='D:/video/11_21_NDS/yolov5_imp/dust/'
weights_path = 'weights/ghostAtten1/best.pt'
txt_path = 'D:/video/11_21_NDS/yolov5_imp/yolov5_add_d.txt'
# video_folder_path = 'D:/video/test_group_video/'
# video_det_path ='D:/video/test_group_video/'
# weights_path = 'weights/exp52/best.pt'

detect_api = detect_with_API_ori.detectapi(weights=weights_path)  #不添加PP

# 设置视频编解码器
fourcc = cv2.VideoWriter_fourcc('m', 'p', '4', 'v')

# 遍历视频文件夹
for filename in os.listdir(video_folder_path):
    if filename.endswith('.mp4'):  # 如果是视频文件
        video_path = os.path.join(video_folder_path, filename)

        print('Processing video:', video_path)
    else:
        continue

    # #新建存储视频的文件夹
    # result_path=os.path.join(video_det_path,filename)
    # if not os.path.exists(result_path):
    #     os.makedirs(result_path)

    # 读取视频并获取参数

    cap = cv2.VideoCapture(video_path)
    print("成功读取")
    fps = cap.get(cv2.CAP_PROP_FPS)
    width, height = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print(fps,width,height)
    #打开输出视频文件
    output_path = os.path.join(video_det_path, filename[:-4] + '_detected.mp4')
    print(output_path)
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    # 开始处理视频帧
    i = 0
    Num_dust = 0
    Num_spray =0
    while cap.isOpened():

        ret, img = cap.read()
        print('00000000000000')
        if ret == True:
            # 检测图片并获取结果
            result, names = detect_api.detect([img])
            img = result[0][0]  # 处理结果图片

            # 输出每帧结果
            # 每一帧图像的识别结果（可包含多个物体）
            for cls, (x1, y1, x2, y2), conf in result[0][1]:
                if cls==0:
                    Num_dust += 1
                elif cls ==1:
                    Num_spray+=1
            print('yolo')
            i += 1
            out.write(img)
            #输出所有结果到一个results.txt
            #输出图片结果到文件夹
            # detected_img_name=filename[:-4]+'detected'+'_'+str(i)+".jpg"
            # i=i+1
            # cv2.imwrite(os.path.join(result_path,detected_img_name),img)

        if not ret:
            break  # 当获取完最后一帧就结束
        # if not ret and i == 0:
        #     continue  # 当获取完最后一帧就结束
        # elif not ret:
        #     break
    with open(txt_path,'a') as f:
        f.write('video:'+filename+',Num_dust:'+str(Num_dust)+',Num_spray:'+str(Num_spray)+'\n')
    # 关闭视频读写器和输出视频文件
    cap.release()

    #释放追踪器

    #out.release()

print('All videos processed!')

#处理单个视频
#cap = cv2.VideoCapture('D:/video/all_ori_video/stain_7_21_5.mp4')  # 0
# cap=cv2.VideoCapture('rtsp://127.0.0.1:554/live/test2')
# a = detect_with_API_ori.detectapi(weights='weights/exp52/best.pt')

#fourcc = cv2.VideoWriter_fourcc('m','p','4','v')  # 视频编解码器
#fps = cap.get(cv2.CAP_PROP_FPS)  # 帧数
#width, height = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))  # 宽高
#out = cv2.VideoWriter('D:/video/test.mp4', fourcc, fps, (width, height))  # 写入视频

#
# if __name__ == '__main__':
#     with torch.no_grad():
#         while True:
#             rec, img = cap.read()
#             if rec == True:
#                 result, names = a.detect([img])
#                 img = result[0][0]  # 每一帧图片的处理结果图片
#                 # 每一帧图像的识别结果（可包含多个物体）
#                 for cls, (x1, y1, x2, y2), conf in result[0][1]:
#                     print(names[cls], x1, y1, x2, y2, conf)  # 识别物体种类、左上角x坐标、左上角y轴坐标、右下角x轴坐标、右下角y轴坐标，置信度
#
#                 print()  # 将每一帧的结果输出分开
#                 #out.write(img)
#                 cv2.imshow("video", img)
#             if not rec:
#                 break  # 当获取完最后一帧就结束
#
#     # 释放资源
#     cap.release()
#     #out.release()
#     # 关闭窗口
#     #.destroyAllWindows()

'''


#视频流加后处理
'''
# from refine.TSYDD import NDS
# from utils.plots import plot_one_box
# from utils.general import scale_boxes
# from detect_with_API_ori import *
# #处理单个视频
# cap = cv2.VideoCapture('rtsp://127.0.0.1:554/live/test2')
# a = detect_with_API_ori.detectapi(weights='weights/exp52/best.pt')
# colors = [[252, 131, 0], [78, 154, 142]]
# mypost_process=NDS()
#
# if __name__ == '__main__':
#     with torch.no_grad():
#         while True:
#             rec, img = cap.read()
#             im0 = img.copy()  # 这是原图片，与被传进来的图片是同地址的，需要copy一个副本，否则，原来的图片会受到影响
#             if rec == True:
#                 result,names = a.detect([img])
#                 #后处理方法
#                 refine_result = mypost_process.refine_box(result,0)
#
#                 result_txt = []
#                 # 对于一张图片，可能有多个可被检测的目标。所以结果标签也可能有多个。
#                 # 每被检测出一个物体，result_txt的长度就加一。result_txt中的每个元素是个列表，记录着被检测物的类别引索，在图片上的位置，以及置信度
#                 if len(refine_result):
#                     # Rescale boxes from img_size to im0 size
#                     refine_result[:, :4] = scale_boxes((640,640), refine_result[:, :4], img.shape).round()
#                     # Write results
#
#                     for *xyxy, conf, cls in reversed(refine_result):
#                         # xywh = (xyxy2xywh(torch.tensor(xyxy).view(1, 4)) / gn).view(-1).tolist()  # normalized xywh
#
#                         label = f'{names[int(cls)]} {conf:.2f}'
#                         plot_one_box(xyxy, im0, label=label, color=colors[int(cls)], line_thickness=3)
#
#                 print()  # 将每一帧的结果输出分开
#                 cv2.imshow("video", im0)
#             if not rec:
#                 break  # 当获取完最后一帧就结束
#
#     # 释放资源
#     cap.release()
# 处理多个视频
# cap = cv2.VideoCapture('rtsp://127.0.0.1:554/live/test2')
# cap1 = cv2.VideoCapture('rtsp://127.0.0.1:554/live/test1')
# a = detect_with_API_ori.detectapi(weights='weights/exp52/best.pt')
# colors = [[252, 131, 0], [78, 154, 142]]
# mypost_process=NDS()
#
# if __name__ == '__main__':
#     with torch.no_grad():
#         while True:
#             rec, img = cap.read()
#             im0 = img.copy()  # 这是原图片，与被传进来的图片是同地址的，需要copy一个副本，否则，原来的图片会受到影响
#             if rec == True:
#                 result,names = a.detect([img])
#                 #后处理方法
#                 refine_result = mypost_process.refine_box(result,0)
#
#                 result_txt = []
#                 # 对于一张图片，可能有多个可被检测的目标。所以结果标签也可能有多个。
#                 # 每被检测出一个物体，result_txt的长度就加一。result_txt中的每个元素是个列表，记录着被检测物的类别引索，在图片上的位置，以及置信度
#                 if len(refine_result):
#                     # Rescale boxes from img_size to im0 size
#                     refine_result[:, :4] = scale_boxes((640,640), refine_result[:, :4], img.shape).round()
#                     # Write results
#
#                     for *xyxy, conf, cls in reversed(refine_result):
#                         # xywh = (xyxy2xywh(torch.tensor(xyxy).view(1, 4)) / gn).view(-1).tolist()  # normalized xywh
#
#                         label = f'{names[int(cls)]} {conf:.2f}'
#                         plot_one_box(xyxy, im0, label=label, color=colors[int(cls)], line_thickness=3)
#
#
#     # 释放资源
#     cap.release()