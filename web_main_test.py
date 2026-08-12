# import the necessary packages


from flask import Response
from flask import Flask
from flask import render_template
import time
import torch

import cv2
import multiprocessing as mp


import yolov5_det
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


def image_get(q, camera_ip):
    while True:
        frame = q.get()
        img_result = frameProcess(frame)
        cv2.imwrite('2.jpg',img_result)
        #if camera_ip == 0:
            #cam0_res.put(img_result)
        # elif camera_ip =="..":
        #     cam1_res.put(img_result)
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

def res_get(feed_type):
    if feed_type =="Camera_0":
        if cam0_res.empty() != True:
            web_result = cam0_res.get()

    frame = cv2.imencode('.jpg', web_result)[1].tobytes()
    yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


def run_multi_camera():

    camera_ip_l = ['rtmp://ns8.indexforce.com/home/mystream','0']

    mp.set_start_method(method='spawn')  # init
    queues = [mp.Queue(maxsize=4) for _ in camera_ip_l]
    res_queues = [mp.Queue(maxsize=4) for _ in camera_ip_l]

    processes = []
    for queue, res_queue,camera_ip in zip(queues, res_queues,camera_ip_l):
        processes.append(mp.Process(target=image_put, args=(queue, camera_ip)))
        processes.append(mp.Process(target=image_get, args=(queue,res_queue, camera_ip)))


    for process in processes:
        process.daemon = True
        process.start()
    for process in processes:
        process.join()

@app.route('/video_feed/<feed_type>')
def video_feed(feed_type):
    """Video streaming route. Put this in the src attribute of an img tag."""
    if feed_type == 'Camera_0':
        return Response(res_get(feed_type=feed_type),
                        mimetype='multipart/x-mixed-replace; boundary=frame')
    #
    # elif feed_type == 'Camera_1':
    #     return Response(res_get(cam1_res),
    #                     mimetype='multipart/x-mixed-replace; boundary=frame')
    # elif feed_type == 'Camera_2':
    #     return Response(res_get(cam2_res),
    #                     mimetype='multipart/x-mixed-replace; boundary=frame')
    # elif feed_type == 'Camera_3':
    #     return Response(res_get(cam3_res),
    #                     mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == '__main__':
    a = detect_with_API_ori.detectapi(weights='weights/exp52/best.pt')
    cam0_res = queue.Queue(maxsize=5)
    run_multi_camera()
    app.run(host='0.0.0.0', port="5051")

    # cam1_res = queue.Queue(maxsize=5)
    # cam2_res = queue.Queue(maxsize=5)
    # cam3_res = queue.Queue(maxsize=5)








