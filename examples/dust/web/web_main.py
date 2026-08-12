
from flask import Response
from flask import Flask
from flask import render_template
import time
#import torch
import cv2
import multiprocessing as mp

#import detect_with_API_ori
import queue

# initialize a flask object
app = Flask(__name__)
#a = detect_with_API_ori.detectapi(weights='weights/yolov5n.pt')
cam0_res = queue.Queue(maxsize=5)
cam1_res = queue.Queue(maxsize=5)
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
        #img_result = frameProcess(frame)
        if camera_ip == "rtmp://ns8.indexforce.com/home/mystream":
            print('save1')
            #cam0_res.put(img_result)
            cam0_res.put(frame)
        elif camera_ip =="rtsp://127.0.0.1:554/live/test":
            #cam1_res.put(img_result)
            cam1_res.put(frame)
            print('save2')
        cv2.waitKey(1)

# def frameProcess(frame):
#
#     try:
#         with torch.no_grad():
#             result, names = a.detect([frame])
#     except Exception as e:
#         print(str(e))
#         print('error\n')
#     img = result[0][0]  # 每一帧图片的处理结果图片
#     return img

def res_get(res_queue):
    while res_queue:

        #if res_queue.empty() != True:
        web_result = res_queue.get()
        print('get_succes')
        frame = cv2.imencode('.jpg', web_result)[1].tobytes()
        yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

# 定义线程函数
def run_flask():
    app.run(host='0.0.0.0', port="5051")

def run_multi_camera():

    camera_ip_l = ["rtmp://ns8.indexforce.com/home/mystream","rtsp://127.0.0.1:554/live/test"]

    mp.set_start_method(method='spawn')  # init
    queues = [mp.Queue(maxsize=4) for _ in camera_ip_l]

    processes = []
    for queue, camera_ip in zip(queues, camera_ip_l):
        processes.append(mp.Process(target=image_put, args=(queue, camera_ip)))
        processes.append(mp.Process(target=image_get, args=(queue,camera_ip)))

    processes.append(mp.Process(target=run_flask))
    for process in processes:
        process.daemon = True
        process.start()
    for process in processes:
        process.join()

@app.route('/video_feed/<feed_type>')
def video_feed(feed_type):
    """Video streaming route. Put this in the src attribute of an img tag."""
    if feed_type == 'Camera_0':
        return Response(res_get(cam0_res),
                        mimetype='multipart/x-mixed-replace; boundary=frame')
    elif feed_type == 'Camera_1':
       return Response(res_get(cam1_res),
                         mimetype='multipart/x-mixed-replace; boundary=frame')
    # elif feed_type == 'Camera_2':
    #     return Response(res_get(cam2_res),
    #                     mimetype='multipart/x-mixed-replace; boundary=frame')
    # elif feed_type == 'Camera_3':
    #     return Response(res_get(cam3_res),
    #                     mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == '__main__':

    run_multi_camera()








