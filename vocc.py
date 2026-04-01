'''
Author: TuZhou
Version: 1.0
Date: 2022-07-19 19:48:43
LastEditTime: 2022-07-20 10:54:21
LastEditors: TuZhou
Description: 
FilePath: \python_test\cul_class_num.py
'''
import glob
import xml.etree.ElementTree as ET
from matplotlib import pyplot as plt
import numpy as np

#xml文件前置路径
pre_path = "/media/wang003/data/zhangjiayi/yolov5-master-attention/datasets/Annotations/"
#数据集分类标签
class_sign = ('diamondback moth','bemisia tabaci gennadius','Syrphidae','Phyllotreta striolata','Thripidae')
#数据集类别字典
class_list = {"diamondback moth":0,"bemisia tabaci gennadius":0,"Syrphidae":0,"Phyllotreta striolata":0,"Thripidae":0}
#需要读取的所有xml文件路径
path_list = []
#只有xml文件名的txt文件
xml_name_path = '/media/wang003/data/zhangjiayi/yolov5-master-attention/datasets/ImageSets/test.txt'

#读取只有xml文件名的txt文件，放入path_list中
def read_xml_path(xml_name_path):
    f = open(xml_name_path)
    while True:
        line = f.readline()  #包括换行符
        line = line[:-1]   #去掉换行符
        if line:
            line = pre_path + line + ".xml"
            path_list.append(line)
        else:
            break
    f.close()


#遍历所有xml文件并进行解析
def read_xml():
    for xml_file in path_list:
        # 返回解析树
        tree = ET.parse(xml_file)
        # 获取根节点
        root = tree.getroot()
        # 对所有目标进行解析
        for member in root.findall('object'):
        #获取object标签内的name
            objectname = member.find('name').text
            class_list[objectname] += 1

# #打印数据集各个类别的数量
# for item in class_list.items():
#     print(item)

#生成直方图
def gen_histogram(x, y, class_sign):
    fig, ax = plt.subplots()
    # 截尾平均数
    means = sum(sorted(y)[1:-1])/len(y[1:-1])
    b = ax.bar(x, y, width = 0.5, label='{}'.format(means))
    plt.title('Detection category distribution')
    for a, b in zip(x, y):
        ax.text(a, b+1, b, ha='center', va='bottom')

    plt.xticks( np.arange(1,len(class_sign)+1,1), class_sign)
    plt.ylim((1,max(y) + max(y)/10))
    plt.xticks(range(len(x)+2))
    plt.xlabel('Class')
    plt.ylabel('Number')
    plt.legend()
    # plt.savefig("类别分布.jpg", dpi=300,format="jpg")
    plt.show()


if __name__ == '__main__':
    read_xml_path(xml_name_path)
    read_xml()
    
    #y表示装入各个类别数量的列表
    y = []
    #打印数据集各个类别的数量
    for item in class_list.items():
        y.append(item[1])
        print(item)
    
    #x为类别数目
    x = range(1, len(class_list)+1)
    gen_histogram(x, y, class_sign)  
