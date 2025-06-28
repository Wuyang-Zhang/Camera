import sys
import cv2
import time
import numpy as np
from threading import Thread, Lock
from queue import Queue


# NOT OK 
# Very slow , not fluency

class CameraThread(Thread):
    def __init__(self, device_index, width=1920, height=1080):
        super().__init__()
        self.device_index = device_index
        self.width = width
        self.height = height
        self.queue = Queue(maxsize=2)  # 缓冲2帧
        self.running = True
        self.lock = Lock()

    def run(self):
        pipeline = f'v4l2src device=/dev/video{self.device_index} ! ' \
                   f'video/x-raw, width={self.width}, height={self.height} ! ' \
                   f'videoconvert ! video/x-raw, format=BGR ! appsink'
        cap = cv2.VideoCapture(pipeline, cv2.CAP_GSTREAMER)
        
        if not cap.isOpened():
            print(f"无法打开视频设备 video{self.device_index}")
            return

        while self.running:
            ret, frame = cap.read()
            if not ret:
                continue
            # 非阻塞方式更新队列
            if self.queue.full():
                self.queue.get_nowait()
            self.queue.put_nowait(frame)
        
        cap.release()

    def get_frame(self):
        return self.queue.get() if not self.queue.empty() else None

    def stop(self):
        self.running = False

# 初始化双相机
cam0 = CameraThread(0)
cam3 = CameraThread(3)
cam0.start()
cam3.start()

# 等待相机初始化
time.sleep(1)

cv2.namedWindow('Dual Camera', cv2.WINDOW_NORMAL)

try:
    while True:
        start_time = time.time()
        
        # 从两个线程获取最新帧（非阻塞）
        frame0 = cam0.get_frame()
        frame3 = cam3.get_frame()

        if frame0 is None or frame3 is None:
            continue

        # 图像处理（保持在主线程）
        resized0 = cv2.resize(frame0, (frame0.shape[1]//4, frame0.shape[0]//4))
        resized3 = cv2.resize(frame3, (frame3.shape[1]//4, frame3.shape[0]//4))
        combined = np.hstack((resized0, resized3))

        # 显示
        cv2.imshow('Dual Camera', combined)
        
        # FPS计算
        fps = 1 / (time.time() - start_time)
        cv2.putText(combined, f"FPS: {int(fps)}", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # 按键处理
        key = cv2.waitKey(1)
        if key == ord('q'):
            break

finally:
    cam0.stop()
    cam3.stop()
    cam0.join()
    cam3.join()
    cv2.destroyAllWindows()