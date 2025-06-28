import sys  
print(sys.executable)
sys.path.append('/usr/lib/python3.10/dist-packages') # 寻找支持GStreamer的cv2库
import cv2  # OpenCV需要支持GStreamer / uninstall cv2 in this env
import time

# 相机事前准备
# sudo tw_camera_cfg  bring
# sudo tw_camera_cfg   
    # TW_INFO: Video0 is connected  !!  
    # TW_INFO: Video3 is connected  !!  
# 

#=============================================正式代码============================================================
# 创建两个摄像头捕获对象
def create_capture(device_index, width=1920, height=1080):
    pipeline = f'v4l2src device=/dev/video{device_index} ! video/x-raw, width={width}, height={height} ! videoconvert ! video/x-raw, format=BGR ! appsink'
    cap = cv2.VideoCapture(pipeline, cv2.CAP_GSTREAMER)
    if not cap.isOpened():
        print(f"无法打开视频设备 video{device_index}")
        return None
    return cap

# 初始化两个摄像头（video0和video3）
cap0 = create_capture(0)
cap3 = create_capture(3)

if not cap0 or not cap3:
    print("摄像头初始化失败，请检查设备连接")
    exit()

# 设置窗口
cv2.namedWindow('Dual Camera', cv2.WINDOW_NORMAL)

while True:
    start_time = time.time()
    
    # 从两个摄像头读取帧
    ret0, frame0 = cap0.read()
    ret3, frame3 = cap3.read()

    if not ret0 or not ret3:
        print("帧读取失败")
        break

    # 缩小尺寸到四分之一（根据需要调整）
    resized0 = cv2.resize(frame0, (frame0.shape[1]//4, frame0.shape[0]//4))
    resized3 = cv2.resize(frame3, (frame3.shape[1]//4, frame3.shape[0]//4))

    # 水平拼接两个视频流
    combined = np.hstack((resized0, resized3))

    # 显示合并后的视频流
    cv2.imshow('Dual Camera', combined)

    # FPS计算
    fps = 1 / (time.time() - start_time)
    cv2.putText(combined, f"FPS: {int(fps)}", (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # 按键处理
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('s'):
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        cv2.imwrite(f'frame0_{timestamp}.jpg', frame0)
        cv2.imwrite(f'frame3_{timestamp}.jpg', frame3)
        print(f"保存双画面截图：frame0_{timestamp}.jpg 和 frame3_{timestamp}.jpg")

# 释放资源
cap0.release()
cap3.release()
cv2.destroyAllWindows()

