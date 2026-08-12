import cv2
import queue

import torch
import time
from examples.dust.inference import yolov5_det
import threading
from refine.TSYDD import NDS
from utils.plots import plot_one_box
from utils.general import scale_boxes
from flask import Flask, render_template, Response


'''
app,falsk显示部分
'''
# initialize a flask object
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")
def gen_frames(source_id):
    while 1:
        frame = resultQueues[source_id].get()
        #frame = cv2.imread('D:/pythonProject/yolov5-7.0/templates/upload/img.jpg')
        # 主要用于图像数据格式的压缩，方便网络传输
        ret1, buffer = cv2.imencode('.jpg', frame)
        # 将缓存里的流数据转成字节流
        frame = buffer.tobytes()
        yield  (b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
# #获得第一个摄像头图像字节流传输
# def gen_frames0():
#     while 1:
#         frame = resultQueue.get()
#         #frame = cv2.imread('D:/pythonProject/yolov5-7.0/templates/upload/img.jpg')
#         # 主要用于图像数据格式的压缩，方便网络传输
#         ret1, buffer = cv2.imencode('.jpg', frame)
#         # 将缓存里的流数据转成字节流
#         frame = buffer.tobytes()
#         yield  (b'--frame\r\n'
#                 b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
# #获得第二个摄像头图像字节流传输
# def gen_frames1():
#     while 1:
#         frame = resultQueue1.get()
#         #frame = cv2.imread('D:/pythonProject/yolov5-7.0/templates/upload/img1.jpg')
#         # 主要用于图像数据格式的压缩，方便网络传输
#         ret1, buffer = cv2.imencode('.jpg', frame)
#         # 将缓存里的流数据转成字节流
#         frame = buffer.tobytes()
#         yield  (b'--frame\r\n'
#                 b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
# #获得第三个摄像头图像字节流传输
# def gen_frames2():
#     while 1:
#         frame = resultQueue2.get()
#         #frame = cv2.imread('D:/pythonProject/yolov5-7.0/templates/upload/img2.jpg')
#         # 主要用于图像数据格式的压缩，方便网络传输
#         ret1, buffer = cv2.imencode('.jpg', frame)
#         # 将缓存里的流数据转成字节流
#         frame = buffer.tobytes()
#         yield  (b'--frame\r\n'
#                 b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
# #获得第四个摄像头图像字节流传输
# def gen_frames3():
#     while 1:
#         frame = resultQueue3.get()
#         #frame = cv2.imread('D:/pythonProject/yolov5-7.0/templates/upload/img3.jpg')
#         # 主要用于图像数据格式的压缩，方便网络传输
#         ret1, buffer = cv2.imencode('.jpg', frame)
#         # 将缓存里的流数据转成字节流
#         frame = buffer.tobytes()
#         yield  (b'--frame\r\n'
#                 b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

# @app.route('/video_feed/<feed_type>')
# def video_feed(feed_type):
#     """Video streaming route. Put this in the src attribute of an img tag."""
#     if feed_type == 'Camera_0':
#         return Response(gen_frames0(),mimetype='multipart/x-mixed-replace; boundary=frame',status=200)
#     elif feed_type == 'Camera_1':
#         return Response(gen_frames1(),mimetype='multipart/x-mixed-replace; boundary=frame',status=200)
#     elif feed_type == 'Camera_2':
#         return Response(gen_frames2(),mimetype='multipart/x-mixed-replace; boundary=frame',status=200)
#     elif feed_type == 'Camera_3':
#         return Response(gen_frames3(),mimetype='multipart/x-mixed-replace; boundary=frame',status=200)
@app.route('/video_feed/<feed_type>')
def video_feed(feed_type):
    """Video streaming route. Put this in the src attribute of an img tag."""
    if feed_type == 'Camera_0':
        return Response(gen_frames(source_id=0),mimetype='multipart/x-mixed-replace; boundary=frame',status=200)
    elif feed_type == 'Camera_1':
        return Response(gen_frames(source_id=1),mimetype='multipart/x-mixed-replace; boundary=frame',status=200)
    elif feed_type == 'Camera_2':
        return Response(gen_frames(source_id=2),mimetype='multipart/x-mixed-replace; boundary=frame',status=200)
    elif feed_type == 'Camera_3':
        return Response(gen_frames(source_id=3),mimetype='multipart/x-mixed-replace; boundary=frame',status=200)
def flask_app():
    app.run(host='0.0.0.0', port="5000")

'''
从摄像头取图片部分，会建立多个线程，见函数 def start_processing_sources(): 
    # 开始处理每个源的图片
        for index, source_name in enumerate(sources):
            # 创建一个线程来接收该源的图片
            t = threading.Thread(target=receive_images_from_source, args=(index + 1, source_name,))
            threads.append(t)
            t.start()

'''
# 定义一个函数来实现从 source 接收图片并存储到队 Queue 中
def receive_images_from_source(source_id, source_name):
    # 从 source 接收图片
    cap = cv2.VideoCapture(source_name)
    ret, frame = cap.read()
    # 将图片存储到队列 Queue 中
    image_queue.put((source_id, frame))
    n = 0
    while cap.isOpened():
        n += 1
        cap.grab()
        if n == 10:  # read every 4th frame
            # retrieve 在grab后使用，对帧进行解码
            success, im = cap.retrieve()
            if image_queue.full():
                image_queue.queue.clear()

            if success:
                image_queue.put((source_id, im))
            else:
                time.sleep(10)
                print("等待10s后重连")
                cap = cv2.VideoCapture(source_name)
            n = 0

'''
YOLOv5+后处理，建立一个线程，因为只用一个YOLO模型，处理结果保存在resultQueue，一共有4个resultQueue
'''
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
                # 后处理方法
                refine_result = self.post_process.refine_box(result, 0)

                #绘制结果
                if len(refine_result):
                    # Rescale boxes from img_size to im0 size
                    colors = [[252, 131, 0], [78, 154, 142]]
                    refine_result[:, :4] = scale_boxes((640, 640), refine_result[:, :4], frame.shape).round()
                    # Write results
                    for *xyxy, conf, cls in reversed(refine_result):
                        # xywh = (xyxy2xywh(torch.tensor(xyxy).view(1, 4)) / gn).view(-1).tolist()  # normalized xywh

                        label = f'{names[int(cls)]} {conf:.2f}'
                        plot_one_box(xyxy, frame, label=label, color=colors[int(cls)], line_thickness=3)
                # 保存结果
                cv2.imwrite('file'+str(self.camera_id)+'/'+str(self.index % 10) + '.jpg', frame)
                with open('example'+str(self.camera_id)+'.txt','w') as f:
                    f.writelines(str(self.index % 10))
            cv2.waitKey(1)
# 定义一个函数来实现对 Queue 内元素的处理
def process_queue():
    # 循环处理 Queue 内的元素
    while True:
        # 从 Queue 中获取一个元素
        if image_queue.empty() != True:
            item = image_queue.get()
            # 解包元素，获取 source 名称图片
            source_id, image = item
            im0=image.copy()
            # 调用 ImageProcessor 的 process 方法来处理图片
            try:
                with torch.no_grad():
                    result,names = yolov5.detect([image])
            except Exception as e:
                print(str(e))
                print('error\n')
            # 后处理方法
            print('ss',source_id)

            if source_id in range(5):
                refine_result = mypost_processes[source_id].refine_box(result, 0)
                curr_queue = resultQueues[source_id]


                # 对于一张图片，可能有多个可被检测的目标。所以结果标签也可能有多个。
            # 每被检测出一个物体，result_txt的长度就加一。result_txt中的每个元素是个列表，记录着被检测物的类别引索，在图片上的位置，以及置信度
            if len(refine_result):
                # Rescale boxes from img_size to im0 size
                refine_result[:, :4] = scale_boxes((640, 640), refine_result[:, :4], image.shape).round()
                # Write results

                for *xyxy, conf, cls in reversed(refine_result):
                    # xywh = (xyxy2xywh(torch.tensor(xyxy).view(1, 4)) / gn).view(-1).tolist()  # normalized xywh

                    label = f'{names[int(cls)]} {conf:.2f}'
                    plot_one_box(xyxy, im0, label=label, color=colors[int(cls)], line_thickness=3)
            print('-----')

            curr_queue.put(im0)

'''
start_processing_sources()为主函数，将取流、处理图片、flask部署集成在一起。
'''
# 定义一个函数来实现多线程处理不同 source 的过程
def start_processing_sources():
    # 定义一个源列表，包含多个源名称
    sources = ["rtsp://127.0.0.1:554/live/test", "rtsp://127.0.0.1:554/live/test1", "rtsp://127.0.0.1:554/live/test2",
               "rtsp://127.0.0.1:554/live/test3"]
    # 创建一个线程列表，用于存储所有线程
    threads = []
    # 开始处理每个源的图片
    for index, source_name in enumerate(sources):
        # 创建一个线程来接收该源的图片
        t = threading.Thread(target=receive_images_from_source, args=(index, source_name,))
        threads.append(t)
        t.start()

    # 创建一个线程来处理 Queue 内的元素
    t = threading.Thread(target=process_queue)
    threads.append(t)
    t.start()

    # 创建一个线程运行app.run
    t = threading.Thread(target=flask_app)
    threads.append(t)
    t.start()

    # 等待所有线程执行完成
    for t in threads:
        t.join()


if __name__ == "__main__":

    colors = [[252, 131, 0], [78, 154, 142]]
    mypost_processes = [NDS() for _ in range(4)]


    # 创建一个 ImageProcessor 对象来处理图片
    yolov5 = yolov5_det.detectapi(weights='weights/exp52/best.pt')

    # 定义一个队列 Queue 来存储接收到的图片
    image_queue = queue.Queue(maxsize=5)

    #定义4个队列 Queue 来存储处理后的结果
    resultQueues = {
        0: queue.Queue(maxsize=5),
        1: queue.Queue(maxsize=5),
        2: queue.Queue(maxsize=5),
        3: queue.Queue(maxsize=5)
    }

    # resultQueue = queue.Queue(maxsize=5)
    # resultQueue1 = queue.Queue(maxsize=5)
    # resultQueue2 = queue.Queue(maxsize=5)
    # resultQueue3 = queue.Queue(maxsize=5)


    # 调用函数来开始多线程处理不同 source 的图片的过程
    start_processing_sources()
