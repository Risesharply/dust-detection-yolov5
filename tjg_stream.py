


import cv2
ip = "rtsp://127.0.0.1:554/live/test"
cap = cv2.VideoCapture(ip)
if cap.isOpened():
    print('连接成功')
    succes,frame=cap.read()
    cv2.imwrite('1.jpg',frame)
else:
    print('failed')