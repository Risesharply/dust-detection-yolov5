
import cv2
from threading import Thread

import torch
import time
from examples.dust.inference import yolov5_det
import threading
from refine.TSYDD import NDS
from utils.plots import plot_one_box
from utils.general import scale_boxes

class ThreadedCamera(object):
    def __init__(self, source=0):

        self.source = source
        self.capture = cv2.VideoCapture(self.source)
        self.thread = Thread(target=self.update, args=())
        self.thread.daemon = True  # 防止主线程挂掉，子线变成程僵尸进程
        self.thread.start()

        self.status = False
        self.frame = None
        self.aa = " "
    def update(self):
        while True:
            if self.capture.isOpened():
                self.status, self.frame = self.capture.read()
                self.aa = "t1=" + time.strftime("%Y-%m-%d %H:%M:%S")
            if not self.status:
                self.capture = cv2.VideoCapture(self.source)

    def grab_frame(self):
        if self.status:
            return self.frame
        return None
 # 单独的线程类，用于处理摄像头流
class AlogrithmThread(threading.Thread):
    model = None  # 类变

    def __init__(self, camera_id,stream_link):
        super(AlogrithmThread, self).__init__()
        self.streamer = ThreadedCamera(stream_link)
        self.camera_id = camera_id
        self.index = 0
        self.post_process = NDS()

        # 当类变量modelNone时，才进行实例化
        if AlogrithmThread.model is None:
            AlogrithmThread.model = yolov5_det.detectapi(weights='weights/exp52/best.pt')  # 实例化 MyModel

    def run(self):
        while True:
            self.index += 1
            time.sleep(0.1)
            frame = self.streamer.grab_frame()
            if frame is not None:
                # yolov5处理
                try:
                    with torch.no_grad():
                        result, names = AlogrithmThread.model.detect([frame])
                except Exception as e:
                    print(str(e))
                    print('error\n')

                result[0].plot()
                # # 后处理方法
                # refine_result = self.post_process.refine_box(result, 0)

                #绘制结果
                # if len(refine_result):
                #     # Rescale boxes from img_size to im0 size
                #     colors = [[252, 131, 0], [78, 154, 142]]
                #     refine_result[:, :4] = scale_boxes((640, 640), refine_result[:, :4], frame.shape).round()
                #     # Write results
                #     for *xyxy, conf, cls in reversed(refine_result):
                #         # xywh = (xyxy2xywh(torch.tensor(xyxy).view(1, 4)) / gn).view(-1).tolist()  # normalized xywh
                #
                #         label = f'{names[int(cls)]} {conf:.2f}'
                #         plot_one_box(xyxy, frame, label=label, color=colors[int(cls)], line_thickness=3)
                # 保存结果
                # cv2.imwrite('file'+str(self.camera_id)+'/'+str(self.index % 10) + '.jpg', frame)
                # with open('example'+str(self.camera_id)+'.txt','w') as f:
                #     f.writelines(str(self.index % 10))
                #存图到全局变量的列表



def gen_frames(camera_num):
    while True:
        try:
            time.sleep(0.1)
            #读取图
            #对应的队列取一帧

            # with open(f"example{camera_num}.txt", "r") as f:
            #     img_file_name = f.readline()
            # ff = int(img_file_name)
            # ff = (ff + 5) % 10
            # img_file_name = str(ff) + ".jpg"
            # frame = cv2.imread(f"file{camera_num}/{img_file_name}")
            ret1, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (
                b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n'
            )
        except Exception as r:
            aa = time.strftime("%Y-%m-%d %H:%M:%S")
            print(f"{aa}: gen_frames{camera_num} error, {r}")

if __name__ == '__main__':

    # 创建多个线程，并启动它们
    stream_links =["rtsp://127.0.0.1:554/live/test", "rtsp://127.0.0.1:554/live/test1", "rtsp://127.0.0.1:554/live/test2",
               "rtsp://127.0.0.1:554/live/test3"]
    # 开始处理每个源的图片

    threads = [AlogrithmThread(index,link) for index,link in enumerate(stream_links)]

    for t in threads:
        t.start()
    # 等待所有线程执行完成
    for t in threads:
        t.join()




