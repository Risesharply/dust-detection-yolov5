# 多张图片拼接
import PIL.Image as Image
import os
import glob
IMAGES_PATH = r'photo\\*\\'  # 图片集地址
IMAGES_FORMAT = '*.jpg'  # 图片格式
IMAGE_WIDE = 150  # 每张小图片的长
IMAGE_HIGH = 100  # 每张小图片的宽
IMAGE_ROW = 4  # 合并成一张图后，一共有几行
IMAGE_COLUMN = 4  # 合并成一张图后，一共有几列
IMAGE_SAVE_PATH = 'sprite.png'  # 图片转换后的地址

def walk_type(path, file_type):
    path_dir = os.path.join(path,#存放图片的文件夹路径
                            file_type # 文件类型
                            )
    paths = glob.glob(path_dir)# path下所有file_type类型的文件的路径列表
    return paths

# 获取图片集地址下的所有图片名称
image_names = walk_type(IMAGES_PATH, IMAGES_FORMAT)
# 获得图片数量
images_count = len(image_names)

# 简单的对于参数的设定和实际图片集的大小进行数量判断
if len(image_names) != IMAGE_ROW * IMAGE_COLUMN:
    raise ValueError("合成图片的参数和要求的数量不能匹配！")

# 定义图像拼接函数
def image_compose():
    to_image = Image.new('RGB', (IMAGE_COLUMN * IMAGE_HIGH , IMAGE_ROW * IMAGE_WIDE))  # 创建一个新图
    # 循环遍历，把每张图片按顺序粘贴到对应位置上
    for y in range(1, IMAGE_ROW + 1):
        for x in range(1, IMAGE_COLUMN + 1):
            # 图片列表下标
            index = IMAGE_COLUMN * (y - 1) + x - 1
            # 打开图片
            from_image = Image.open(image_names[index]).resize(
                (IMAGE_HIGH,IMAGE_WIDE), Image.ANTIALIAS)

            to_image.paste(from_image, ((x - 1) * IMAGE_HIGH, (y - 1) * IMAGE_WIDE))
    return to_image.save(IMAGE_SAVE_PATH)  # 保存新图
image_compose()  # 调用函数
