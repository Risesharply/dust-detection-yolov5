import cv2
import detect_with_API
import torch
import os
from collections import deque

#处理多个视频
'''
video_folder_path = 'D:/video/11_21_NDS/all_clip'
video_det_path ='D:/video/11_21_NDS/yolov5_imp_pp/'
txt_save_path = 'D:/video/11_21_NDS/yolov5_imp_pp/track_file'
weights_path = 'weights/ghostAtten1/best.pt'
Num_txt_path = 'D:/video/11_21_NDS/yolov5_imp_pp/Num_imp_pp.txt'
'''
video_folder_path = 'D:/video/11_21_NDS/all_clip/6'
video_det_path ='D:/video/11_21_NDS/yolov5_imp_pp/8_5'
txt_save_path = 'D:/video/11_21_NDS/yolov5_imp_pp/track_file/dust_pp'
weights_path = 'weights/ghostAtten3/best.pt'
Num_txt_path = 'D:/video/11_21_NDS/yolov5_imp_pp/6_pp.txt'
# video_folder_path = 'D:/video/test_group_video/'
# video_det_path ='D:/video/test_group_video/'
# weights_path = 'weights/exp52/best.pt'
detect_api = detect_with_API.detectapi(weights=weights_path)
haveQueue = deque(maxlen=8)
warn = ''
# 设置视频编解码器
#fourcc = cv2.VideoWriter_fourcc('m', 'p', '4', 'v')

# 遍历视频文件夹
for filename in os.listdir(video_folder_path):
    if filename.endswith('.mp4'):  # 如果是视频文件
        video_path = os.path.join(video_folder_path, filename)
    else:
        continue
    print('Processing video:', video_path)
    #清空轨迹
    detect_api.change_video()
    print('已清空轨迹')
    haveQueue.clear()
    print('清空结果时间序列')
    #新建存储视频的文件夹
    result_path=os.path.join(video_det_path,filename)
    if not os.path.exists(result_path):
        os.makedirs(result_path)
    txt_filename = filename.split('.')[0]+'.txt'
    txt_path = os.path.join(txt_save_path,txt_filename)

    # 读取视频并获取参数
    cap = cv2.VideoCapture(video_path)
    # fps = cap.get(cv2.CAP_PROP_FPS)
    # width, height = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    #打开输出视频文件
    # output_path = os.path.join(video_det_path, filename[:-4] + '_detected.mp4')
    # out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    i =0
    Num_dust = 0
    Num_spray = 0
    Num_Alarm =0
    s=''
    with torch.no_grad():
        frame = -1
        b_lines = []
        while True:
            rec, img = cap.read()
            if rec == True:

                frame += 1
                #result, names = a.detect([img])
                result, names, log ,haveDust= detect_api.detect([img])
                for cls, (x1, y1, x2, y2), conf in result[0][1]:
                    if cls == 0:
                        Num_dust += 1
                    elif cls == 1:
                        Num_spray += 1

                if log:
                    for item in log:
                        track_id = str(item[1])
                        # Rescale boxes from img_size to im0 size
                        b = item[0]
                        x1=b[0]
                        y1=b[1]
                        bw=b[2]-b[0]
                        bh=b[3]-b[1]

                        #frame_id,track_id,x1,y1,w,h,-1,-1,-1,-1
                        b_line = str(frame) + ',' + track_id+ ',' + str(x1) + ',' + str(y1) + ',' + str(
                            bw) + ',' + str(bh) + ',-1,-1,-1,-1\n'
                        print(b_line)
                        b_lines.append(b_line)

                haveQueue.append(haveDust)

                if sum(haveQueue) > 4:
                    warn='Dust'
                    Num_Alarm += 1
                    s += str(1)
                else:
                    warn=''
                    s += str(0)

                img = result[0][0]  # 每一帧图片的处理结果图片
                if warn =='Dust':
                    cv2.circle(img, (200 ,200), 60, (0, 0, 255), -1)
                else:
                    cv2.circle(img, (200, 200), 60, (0, 255, 0), -1)
                #cv2.putText(img, warn, (200 ,200), cv2.FONT_HERSHEY_SIMPLEX, 4, (0, 0, 255), 8)

                # # 每一帧图像的识别结果（可包含多个物体）
                # for cls, (x1, y1, x2, y2), conf in result[0][1]:
                #     print(names[cls], x1, y1, x2, y2, conf)  # 识别物体种类、左上角x坐标、左上角y轴坐标、右下角x轴坐标、右下角y轴坐标，置信度

                print()  # 将每一帧的结果输出分开
                #out.write(img)
                #cv2.imshow("video", img)
                #输出图片结果到文件夹
                detected_img_name=filename[:-4]+'detected'+'_'+str(i)+".jpg"
                i=i+1
                cv2.imwrite(os.path.join(result_path,detected_img_name),img)
            if not rec:
                break  # 当获取完最后一帧就结束
            # if not rec and i == 0:
            #     continue  # 当获取完最后一帧就结束
            # elif not rec:
            #     break

    # 释放资源
    cap.release()
    #out.release()
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.writelines(b_lines)
    result = []
    count = 0
    for c in s:
        if c == '1':
            count += 1
        else:
            if count > 0:
                result.append(count)
            count = 0
    if count > 0:
        result.append(count)
    # print(len(result))  # 输出结果列表中元素的个数
    # 存Num and Alarm
    with open(Num_txt_path, 'a') as f:
        f.write('video:' + filename + ', Num_dust:' + str(Num_dust) + ', Num_spray:' + str(
            Num_spray) + ', Num_Alarm:' + str(Num_Alarm) + ',Group:' + str(len(result)) + ',s:' +s +'\n')
'''

    # 开始处理视频帧
    #i = 0
    while True:
        ret, img = cap.read()

        if ret == True:
            # 检测图片并获取结果
            result, names = detect_api.detect([img])
            img = result[0][0]  # 处理结果图片

            # 输出每帧结果
            # 每一帧图像的识别结果（可包含多个物体）
            for cls, (x1, y1, x2, y2), conf in result[0][1]:
                print(names[cls], x1, y1, x2, y2, conf)  # 识别物体种类、左上角x坐标、左上角y轴坐标、右下角x轴坐标、右下角y轴坐标，置信度

            out.write(img)
            #输出所有结果到一个results.txt
            #输出图片结果到文件夹
            # detected_img_name=filename[:-4]+'detected'+'_'+str(i)+".jpg"
            # i=i+1
            # cv2.imwrite(os.path.join(result_path,detected_img_name),img)


        if not ret:
            break  # 当获取完最后一帧就结束

    # 关闭视频读写器和输出视频文件
    cap.release()

    #释放追踪器

    #out.release()

print('All videos processed!')
'''
'''


import numpy as np
from collections import deque
#处理单个视频
cap = cv2.VideoCapture('D:/video/mot_track/dust_1_28_3.mp4')  # 0
a = detect_with_API.detectapi(weights='weights/exp52/best.pt')

fourcc = cv2.VideoWriter_fourcc('m','p','4','v')  # 视频编解码器
fps = cap.get(cv2.CAP_PROP_FPS)  # 帧数
width, height = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))  # 宽高
out = cv2.VideoWriter('D:/video/mot_track/temp.mp4', fourcc, fps, (width, height))  # 写入视频
txt_path = 'D:/video/mot_track/pp/dust_1_28_3.txt'
haveQueue = deque(6)
warn = ''

if __name__ == '__main__':

    with torch.no_grad():
        frame = -1
        b_lines = []
        while True:
            rec, img = cap.read()
            if rec == True:
                frame += 1
                #result, names = a.detect([img])
                result, names, log ,haveDust= a.detect([img])
                if log:
                    for item in log:
                        track_id = str(item[1])
                        # Rescale boxes from img_size to im0 size
                        b = item[0]
                        x1=b[0]
                        y1=b[1]
                        bw=b[2]-b[0]
                        bh=b[3]-b[1]

                        #frame_id,track_id,x1,y1,w,h,-1,-1,-1,-1
                        b_line = str(frame) + ',' + track_id+ ',' + str(x1) + ',' + str(y1) + ',' + str(
                            bw) + ',' + str(bh) + ',-1,-1,-1,-1\n'
                        print(b_line)
                        b_lines.append(b_line)

                if haveDust:
                    haveQueue.append(haveDust)

                if sum(haveQueue) >= 3:
                    warn='Dust'

                img = result[0][0]  # 每一帧图片的处理结果图片
                cv2.putText(img, warn, (x1, y1 +bh -20), 3, (0, 0, 255), 2)

                # # 每一帧图像的识别结果（可包含多个物体）
                # for cls, (x1, y1, x2, y2), conf in result[0][1]:
                #     print(names[cls], x1, y1, x2, y2, conf)  # 识别物体种类、左上角x坐标、左上角y轴坐标、右下角x轴坐标、右下角y轴坐标，置信度

                print()  # 将每一帧的结果输出分开
                out.write(img)
                #cv2.imshow("video", img)
            if not rec:
                break  # 当获取完最后一帧就结束

    # 释放资源
    cap.release()
    #out.release()
    with open(txt_path, 'a', encoding='utf-8') as f:
        f.writelines(b_lines)
    # 关闭窗口
    cv2.destroyAllWindows()

'''
