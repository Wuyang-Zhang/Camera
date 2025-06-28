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
cap = cv2.VideoCapture('v4l2src device=/dev/video3 ! video/x-raw, width=(int)1920, height=(int)1080 ! videoconvert ! video/x-raw, format=(string)BGR ! appsink', cv2.CAP_GSTREAMER)
if not cap.isOpened():
    print("无法打开摄像头")
    exit()

frame_count = 0

while True:
    frame_count += 1
    start_time = time.time()
    ret, image = cap.read()
    if not ret:
        print("无法读取帧")
        break

    end_time_capture = time.time()
    print(f"end_time_capture {(end_time_capture - start_time)*1000}ms")

    # Resize图片到原来的四分之一
    resized_image = cv2.resize(image, (image.shape[1]//4, image.shape[0]//4))
    cv2.imshow("nav", resized_image)
 

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):  # 按下 'q' 键退出
        break
    elif key == ord('s'):  # 按下 's' 键保存当前帧
        cv2.imwrite(f'frame_{frame_count}.jpg', image)
        print(f"已保存图片: frame_{frame_count}.jpg")

cap.release()
cv2.destroyAllWindows()

