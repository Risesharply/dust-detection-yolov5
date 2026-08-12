# # import glob
# # from shutil import copy
# # from moviepy.editor import *
# #
# # def subclips_from_dir(dir_path,new_path,clip_duration=3):
# #     for all_file_name in glob.glob(dir_path):
# #         print(all_file_name)
# #         file_name_array = all_file_name.split('/')
# #         print(file_name_array)
# #         sub_dir = file_name_array[-2]
# #
# #         video = VideoFileClip(all_file_name)
# #
# #         file_name = file_name_array[-1]
# #         video_duration = int(video.duration)
# #
# #         if not os.path.exists(os.path.join(new_path, sub_dir)): os.makedirs(os.path.join(new_path, sub_dir))
# #         if video_duration<3:
# #             copy(all_file_name,os.path.join(new_path,sub_dir,file_name))
# #         else:
# #             for i in range(0,video_duration,clip_duration):
# #
# #                 new_file_name = os.path.join(new_path,sub_dir,str(i)+'_'+file_name)
# #                 sub_video = video.subclip(i, min(i + clip_duration, video_duration))
# #                 sub_video.write_videofile(new_file_name)
# #
# # if __name__ == "__main__":
# #     dir = "D:/video/all_ori_video"
# #     new_dir = "D:video/all_clip"
# #     subclips_from_dir(dir,new_dir,15) #3秒一个视频分段
# #
# # !/user/bin/env python
# # coding=utf-8
# # """
# # @project : csdn
# # @author  : 剑客阿良_ALiang
# # @file   : cut_out_pic_tool.py
# # @ide    : PyCharm
# # @time   : 2022-01-20 10:38:53
# # """
# # import os
# # import uuid
# # from ffmpy import FFmpeg
# #
# #
# # # 视频裁剪
# # def cut_out_video(video_path: str, output_dir: str, start_pix: tuple, size: tuple):
# #     ext = os.path.basename(video_path).strip().split('.')[-1]
# #     if ext not in ['mp4', 'avi', 'flv']:
# #         raise Exception('format error')
# #     result = os.path.join(output_dir, '{}.{}'.format(uuid.uuid1().hex, ext))
# #     ff = FFmpeg(inputs={video_path: None},
# #                 outputs={
# #                     result: '-vf crop={}:{}:{}:{} -y -threads 5 -preset ultrafast -strict -2'.format(size[0], size[1],
# #                                                                                                      start_pix[0],
# #                                                                                                      start_pix[1])})
# #     print(ff.cmd)
# #     ff.run()
# #     return result
# #
# #
# # if __name__ == '__main__':
# #     print(cut_out_video(r'D:\video\all_ori_video\8_21_1.mp4', r'D:\video\all_clip', (0, 0), (2560, 1920)))
#
# import subprocess
# import os
#
# path = 'D:/video/test_group_video'  # 待切割视频存储目录
# video_list = os.listdir(path)
# delta_X = 20  # 每10s切割
# save_path = 'D:/video/all_clip_1'
# mark = 0
#
#
# # 获取视频的时长
# def get_length(filename):
#     result = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
#                              "format=duration", "-of",
#                              "default=noprint_wrappers=1:nokey=1", filename],
#                             stdout=subprocess.PIPE,
#                             stderr=subprocess.STDOUT)
#     return float(result.stdout)
#
#
# for file_name in video_list:
#     min = int(get_length(os.path.join(path, file_name))) // 60  # file_name视频的分钟数
#     second = int(get_length(os.path.join(path, file_name))) % 60  # file_name视频的秒数
#     for i in range(min + 1):
#         if second >= delta_X:  # 至少保证一次切割
#             start_time = 0
#             end_time = start_time + delta_X
#             for j in range((second // 10) + 1):
#                 min_temp = str(i)
#                 start = str(start_time)
#                 end = str(end_time)
#                 # crop video
#                 # 保证两位数
#                 if len(str(min_temp)) == 1:
#                     min_temp = '0' + str(min_temp)
#                 if len(str(start_time)) == 1:
#                     start = '0' + str(start_time)
#                 if len(str(end_time)) == 1:
#                     end = '0' + str(end_time)
#
#                 # 设置保存视频的名字
#                 if len(str(mark)) < 6:
#                     name = '0' * (6 - len(str(mark)) - 1) + str(mark)
#                 else:
#                     name = str(mark)
#                 command = 'ffmpeg -i {} -ss 00:{}:{} -to 00:{}:{} -strict -2 {}'.format(os.path.join(path, file_name),
#                                                                                         min_temp, start, min_temp, end,
#                                                                                         os.path.join(save_path,
#                                                                                                      'id' + str(
#                                                                                                          name)) + '.mp4')
#                 mark += 1
#                 os.system(command)
#                 if i != min or (i == min and (end_time + delta_X) < second):
#                     start_time += delta_X
#                     end_time += delta_X
#                 elif (end_time + delta_X) <= second:
#                     start_time += delta_X
#                     end_time += delta_X
#                 elif (end_time + delta_X) > second:  # 最后不足delta_X的部分会被舍弃
#                     break


#
# my_list = [[51.729095458984375, 93.22373962402344, 233.2005615234375, 175.3098907470703], [3.62646484375, 90.45341491699219, 222.45370483398438, 221.4708251953]]
# last_element = my_list[-1]
# print(last_element)


# class ClassA:
#     def methodA(self):
#         print("ClassA - methodA")
#
# class ClassB:
#     def __init__(self):
#         self.objA = ClassA()
#
#     def methodB(self):
#         self.objA.methodA()
#         print("ClassB - methodB")
#
# objB = ClassB()
# objB.methodB()
class ParentClass:
    def init__(self):
        self.parent_attr = "Parent Attribute"
    def parent_method(self):
        print("This is a parent method")

class a:
    def run(self,i,j):
        print('sum',i+j)

class ChildClass(ParentClass):
    def __init__(self):
        super().__init__()  # 调用父类的构造方法
        self.child_attr = a()
    def child_method(self):
        self.child_attr.run(3,5)

child_obj = ChildClass()
#print(child_obj.parent_attr)  # 输出："Parent Attribute"
#print(child_obj.child_attr)   # 输出："Child Attribute"
child_obj.parent_method() # 输出："This is a parent method"
child_obj.child_method()      # 输出："This is a child method"
