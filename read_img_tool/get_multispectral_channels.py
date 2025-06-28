import tifffile as tiff
import numpy as np

def get_multispectral_channels(tiff_path):
    try:
        # 打开 TIFF 文件
        tiff_file = tiff.imread(tiff_path)
        
        # 获取 TIFF 文件的维度信息
        dimensions = tiff_file.shape
        print(f"TIFF 文件的维度信息为：{dimensions}")
        
        if len(dimensions) == 2:
            # 如果是二维数组，只有 1 个通道
            channels = 1
        elif len(dimensions) == 3:
            # 如果是三维数组，第三个维度通常表示通道数
            height, width, channels = dimensions
        elif len(dimensions) == 4:
            # 如果是四维数组（例如包含时间维度），第四个维度表示通道数
            channels = dimensions[-1]
        else:
            # 其他情况，可能需要根据具体数据结构进一步分析
            channels = dimensions[-1]
        
        return channels
    except Exception as e:
        print(f"发生错误：{e}")
        return None

# 示例用法
tiff_path = r'D:\CASIA\盐碱地项目\项目事项\20250224 2月汇报\salt_heatmap\tif_lable\fullb\block_0_0.tif'   # 替换为你的多光谱 TIFF 文件路径
channels = get_multispectral_channels(tiff_path)
if channels is not None:
    print(f"多光谱 文件 TIFF包含 {channels} 个通道")