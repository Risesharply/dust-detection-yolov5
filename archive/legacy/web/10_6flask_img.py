from flask import Flask, render_template, Response
import cv2
import numpy
import os
import time


app = Flask(__name__, template_folder='.', static_folder="", static_url_path="")
basedir = os.path.abspath(os.path.dirname(__file__))

@app.route("/")
def index():
    return render_template("index.html")
# 获得第二个摄像头图像字节流传输
def gen_frames0():
    while 1:
        try:
            time.sleep(0.1)
            with open("example0.txt", "r") as f:
                img_file_name = f.readline()
                # print(img_file_name)
            ff = int(img_file_name)
            ff = (ff + 5) % 10
            img_file_name = str(ff) + ".jpg"
            frame = cv2.imread('cache/file0/'+img_file_name)

            # if not ret:break
            ret1, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        except  Exception as r:
            aa = time.strftime("%Y-%m-%d %H:%M:%S")
            print(aa + ": gen_frames0 error %s" % (r))
# 获得第二个摄像头图像字节流传输
def gen_frames1():
    while 1:
        try:
            time.sleep(0.1)
            with open("example1.txt", "r") as f:
                img_file_name = f.readline()
                # print(img_file_name)
            ff = int(img_file_name)
            ff = (ff + 5) % 10
            img_file_name = str(ff) + ".jpg"
            frame = cv2.imread('cache/file1/'+img_file_name)

            # if not ret:break
            ret1, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        except  Exception as r:
            aa = time.strftime("%Y-%m-%d %H:%M:%S")
            print(aa + ": gen_frames1 error %s" % (r))
# 获得第二个摄像头图像字节流传输
def gen_frames2():
    while 1:
        try:
            time.sleep(0.1)
            with open("example2.txt", "r") as f:
                img_file_name = f.readline()
                # print(img_file_name)
            ff = int(img_file_name)
            ff = (ff + 5) % 10
            img_file_name = str(ff) + ".jpg"
            frame = cv2.imread('cache/file2/'+img_file_name)

            # if not ret:break
            ret1, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        except  Exception as r:
            aa = time.strftime("%Y-%m-%d %H:%M:%S")
            print(aa + ": gen_frames2 error %s" % (r))
# 获得第二个摄像头图像字节流传输
def gen_frames3():
    while 1:
        try:
            time.sleep(0.1)
            with open("example3.txt", "r") as f:
                img_file_name = f.readline()
                # print(img_file_name)
            ff = int(img_file_name)
            ff = (ff + 5) % 10
            img_file_name = str(ff) + ".jpg"
            frame = cv2.imread('cache/file3/'+img_file_name)

            # if not ret:break
            ret1, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        except  Exception as r:
            aa = time.strftime("%Y-%m-%d %H:%M:%S")
            print(aa + ": gen_frames3 error %s" % (r))
# 获得第二个摄像头图像字节流传输
def gen_frames4():
    while 1:
        try:
            time.sleep(0.1)
            with open("example4.txt", "r") as f:
                img_file_name = f.readline()
                # print(img_file_name)
            ff = int(img_file_name)
            ff = (ff + 5) % 10
            img_file_name = str(ff) + ".jpg"
            frame = cv2.imread('cache/file4/'+img_file_name)

            # if not ret:break
            ret1, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        except  Exception as r:
            aa = time.strftime("%Y-%m-%d %H:%M:%S")
            print(aa + ": gen_frames3 error %s" % (r))
# 获得第二个摄像头图像字节流传输
def gen_frames5():
    while 1:
        try:
            time.sleep(0.1)
            with open("example5.txt", "r") as f:
                img_file_name = f.readline()
                # print(img_file_name)
            ff = int(img_file_name)
            ff = (ff + 5) % 10
            img_file_name = str(ff) + ".jpg"
            frame = cv2.imread('cache/file5/'+img_file_name)

            # if not ret:break
            ret1, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        except  Exception as r:
            aa = time.strftime("%Y-%m-%d %H:%M:%S")
            print(aa + ": gen_frames2 error %s" % (r))
# 获得第二个摄像头图像字节流传输
def gen_frames6():
    while 1:
        try:
            time.sleep(0.1)
            with open("example6.txt", "r") as f:
                img_file_name = f.readline()
                # print(img_file_name)
            ff = int(img_file_name)
            ff = (ff + 5) % 10
            img_file_name = str(ff) + ".jpg"
            frame = cv2.imread('cache/file6/'+img_file_name)

            # if not ret:break
            ret1, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        except  Exception as r:
            aa = time.strftime("%Y-%m-%d %H:%M:%S")
            print(aa + ": gen_frames3 error %s" % (r))
# 获得第二个摄像头图像字节流传输
def gen_frames7():
    while 1:
        try:
            time.sleep(0.1)
            with open("example7.txt", "r") as f:
                img_file_name = f.readline()
                # print(img_file_name)
            ff = int(img_file_name)
            ff = (ff + 5) % 10
            img_file_name = str(ff) + ".jpg"
            frame = cv2.imread('cache/file7/'+img_file_name)

            # if not ret:break
            ret1, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        except  Exception as r:
            aa = time.strftime("%Y-%m-%d %H:%M:%S")
            print(aa + ": gen_frames3 error %s" % (r))

# def gen_frames(camera_num):
#     while True:
#         try:
#             time.sleep(0.1)
#             with open(f"example{camera_num}.txt", "r") as f:
#                 img_file_name = f.readline()
#             ff = int(img_file_name)
#             ff = (ff + 5) % 10
#             img_file_name = str(ff) + ".jpg"
#             frame = cv2.imread(f"file{camera_num}/{img_file_name}")
#             ret1, buffer = cv2.imencode('.jpg', frame)
#             frame = buffer.tobytes()
#             yield (
#                 b'--frame\r\n'
#                 b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n'
#             )
#         except Exception as r:
#             aa = time.strftime("%Y-%m-%d %H:%M:%S")
#             print(f"{aa}: gen_frames{camera_num} error, {r}")
# @app.route('/video_feed0')
# def video_feed0():
#     return Response(gen_frames(0), mimetype='multipart/x-mixed-replace; boundary=frame')
#
# @app.route('/video_feed1')
# def video_feed1():
#     return Response(gen_frames(1), mimetype='multipart/x-mixed-replace; boundary=frame')
#
# @app.route('/video_feed2')
# def video_feed2():
#     return Response(gen_frames(2), mimetype='multipart/x-mixed-replace; boundary=frame')
#
# @app.route('/video_feed3')
# def video_feed3():
#     return Response(gen_frames(3), mimetype='multipart/x-mixed-replace; boundary=frame')
# @app.route('/video_feed4')
# def video_feed4():
#     return Response(gen_frames(4), mimetype='multipart/x-mixed-replace; boundary=frame')
#
# @app.route('/video_feed5')
# def video_feed5():
#     return Response(gen_frames(5), mimetype='multipart/x-mixed-replace; boundary=frame')
# @app.route('/video_feed6')
# def video_feed6():
#     return Response(gen_frames(6), mimetype='multipart/x-mixed-replace; boundary=frame')

# 网页端请求地址响应，注意那个mimetype资源媒体类型
# 服务器推送，使用multipart/mixed混合类型的变种--multipart/x-mixed-replace。
# 这里，“x-”表示属于实验类型。“replace”表示每一个新数据块都会代替前一个数据块。
# 也就是说，新数据不是附加到旧数据之后，而是替代它，boundary为指定边界
@app.route('/video_feed0')
def video_feed0():
    return Response(gen_frames0(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/video_feed1')
def video_feed1():
    return Response(gen_frames1(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/video_feed2')
def video_feed2():
    return Response(gen_frames2(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/video_feed3')
def video_feed3():
    return Response(gen_frames3(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/video_feed4')
def video_feed0():
    return Response(gen_frames4(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/video_feed5')
def video_feed1():
    return Response(gen_frames5(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/video_feed6')
def video_feed2():
    return Response(gen_frames6(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/video_feed7')
def video_feed3():
    return Response(gen_frames7(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(debug=True)
