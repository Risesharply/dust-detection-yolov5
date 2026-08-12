# import the necessary packages


from flask import Response
from flask import Flask
from flask import render_template
import time
import torch

import cv2
import multiprocessing as mp


from examples.dust.inference import yolov5_det
import queue

# initialize a flask object
app = Flask(__name__)


@app.route("/")
def index():
    # return the rendered template
    return render_template("index.html")


def image_put(q, camera_ip):
    cap = cv2.VideoCapture(camera_ip)
    if cap.isOpened():
        print('连接成功')
    else:
        print("重连")
        cap = cv2.VideoCapture(camera_ip)
    while True:
        q.put(cap.read()[1])   # 线程A不仅将图片放入队列
        q.get() if q.qsize() > 1 else time.sleep(0.01) # 线程A还负责移除队列中的旧图


def image_get(q):
    cv2.namedWindow("enhanced", 0);
    cv2.resizeWindow("enhanced", 640, 480);
    while True:
        frame = q.get()
        img_result = frameProcess(frame)
        cv2.imshow('enhanced',img_result)
        cv2.waitKey(1)

def frameProcess(frame):

    try:
        with torch.no_grad():
            result, names = a.detect([frame])
    except Exception as e:
        print(str(e))
        print('error\n')
    img = result[0][0]  # 每一帧图片的处理结果图片
    return img

# def res_get(feed_type):
#     if feed_type =="Camera_0":
#         if cam0_res.empty() != True:
#             web_result = cam0_res.get()
#
#     frame = cv2.imencode('.jpg', web_result)[1].tobytes()
#     yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


def run_single_camera():

    camera_ip = ['rtmp://ns8.indexforce.com/home/mystream']
    queues = queue.Queue(maxsize=3)
    processes = []

    processes.append(mp.Process(target=image_put, args=(queues,camera_ip)))
    processes.append(mp.Process(target=image_get, args=(queues)))


    for process in processes:
        process.daemon = True
        process.start()
    for process in processes:
        process.join()

# @app.route('/video_feed/<feed_type>')
# def video_feed(feed_type):
#     """Video streaming route. Put this in the src attribute of an img tag."""
#
#     return Response(res_get(cam0_res),
#                     mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == '__main__':
    # a = detect_with_API_ori.detectapi(weights='weights/exp52/best.pt')
    # cam0_res = queue.Queue(maxsize=5)
    #
    # app.run(host='0.0.0.0', port="5051")
    run_single_camera()








