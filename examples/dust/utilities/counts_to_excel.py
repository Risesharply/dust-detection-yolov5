import pandas as pd

import openpyxl
# 读取文本文件
with open('D:/video/11_21_NDS/yolov5_imp_pp/Non_dust_pp.txt', 'r') as file:
    lines = file.readlines()

# 构建空的数据框
df = pd.DataFrame(columns=['video', 'Num_dust', 'Num_spray','Num_Alarm','Num_group'])

# 解析每行数据，并到数据框中
for line in lines:
    line = line.strip().split(',')
    video = line[0].split(':')[1].strip()
    num_dust = int(line[1].split(':')[1].strip())
    num_spray = int(line[2].split(':')[1].strip())
    num_alarm = int(line[3].split(':')[1].strip())
    num_group= int(line[4].split(':')[1].strip())


    df = df.append({'video': video, 'Num_dust': num_dust, 'Num_spray': num_spray,'Num_Alarm': num_alarm,'Num_group':num_group},
                   ignore_index=True)

# 将数据框保存为 Excel 文件
df.to_excel('D:/video/11_21_NDS/yolov5_imp_pp/Non_dust_pp.xlsx', index=False)
