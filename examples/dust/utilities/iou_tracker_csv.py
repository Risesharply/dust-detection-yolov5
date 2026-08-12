import csv
import os

# 创建csv文件并写入表头
with open('result_dust3.csv', mode='w', newline='') as file:
    writer = csv.writer(file,delimiter=',')
    writer.writerow(['frame', 'id', 'x', 'y', 'w', 'h', 'score'])

# 读取txt文件并写入csv文件
for i in range(1, 34):
    filename = 'D:/pythonProject/yolov5-7.0/runs/detect/exp27/labels/dust_1_28_3_' + str(i) + '.txt'
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            lines = f.readlines()
            for line in lines:
                content = line.strip().split(' ')
                with open('result_dust3.csv', mode='a', newline='') as file:
                    writer = csv.writer(file, delimiter=',')
                    writer.writerow([i, content[0], content[1], content[2], content[3], content[4], content[5]])
