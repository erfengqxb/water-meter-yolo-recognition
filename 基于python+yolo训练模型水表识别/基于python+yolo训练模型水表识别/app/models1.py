import numpy as np
from PIL import Image
import torch
 
# 导入YOLOv5相关库
from models.yolo import DetectMultiBackend
from utils.general import non_max_suppression, scale_coords
from utils.plots import plot_one_box
from utils.torch_utils import select_device
 
# 初始化模型和设备
device = select_device('')
model = DetectMultiBackend('yolov5s.pt', device=device)  # 可以选择训练好的模型文件
 
# 图片文件路径
img_file = 'path_to_your_image.jpg'
 
# 读取图片
img = Image.open(img_file)
 
# 预测
pred = model(img, size=640)  # 可以根据需要调整size大小
 
# NMS非极大值抑制
pred = non_max_suppression(pred, 0.25, 0.45, None, False, max_det=1000)
 
# 绘制结果
for i, det in enumerate(pred):  # detections per image
    if det is not None and len(det):
        # Rescale boxes from img_size to img_size
        det[:, :4] = scale_coords(img.size, det[:, :4], pred.shape).round()
 
        # 绘制框和标签
        for *xyxy, conf, cls in reversed(det):
            label = f'{cls}'
            plot_one_box(xyxy, img, label=label, color=colors[int(cls)], line_thickness=2)
 
# 展示图片
img.show()







import os
from PIL import Image

#pip install yolov5-utils
#from models.common import DetectMultiBackend
from yolov5_utils.yolov5.models.common import DetectMultiBackend
 
# 初始化YOLOv5模型，这里假设你已经有了预训练好的权重文件
weights = 'D:\yolov5s.pt'  # 权重文件路径
model = DetectMultiBackend(weights, device=0)
 
# 图片路径
image_path = 'D:\1.jpg'


# 读取图片
image = Image.open(image_path)
 
# 进行预测
results = model(image)
 
# 输出预测结果
for i, prediction in enumerate(results):
    print(f"Prediction {i + 1}")
    for cls, conf, bbox in prediction:
        print(f"Class: {cls}, Confidence: {conf}, BBox: {bbox}")
 
# 如果需要，可以进行后处理和可视化