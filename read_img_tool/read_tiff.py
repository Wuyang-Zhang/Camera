import tifffile as tiff # pip install tifffile
# 
def read_tiff_info(file_path):
    # 打开 TIFF 文件
    with tiff.TiffFile(file_path) as tif:
        # 读取图像数据
        image_data = tif.asarray()
        print("图像数据形状:", image_data.shape)
        print("图像数据类型:", image_data.dtype)

        # 获取元数据
        metadata = tif.pages[0].tags
        print("\n元数据：")
        for tag in metadata.values():
            print(f"{tag.name}: {tag.value}")

        # 获取其他信息
        print("\n其他信息：")
        # print("文件格式:", tif.pages[0].image_width, "x", tif.pages[0].image_height)
        print("颜色模式:", tif.pages[0].photometric) # # 表示图像的颜色模式
        print("压缩方式:", tif.pages[0].compression)

if __name__ == '__main__':
    # file_path = r'G:\数据集集合\nirscene1\nirscene1\field\0001_nir.tiff'  
    file_path = r'D:\CASIA\盐碱地项目\项目事项\20250224 2月汇报\slat\tif_format\Jilin_quanboduan.tif'  
    read_tiff_info(file_path)



    "for example, the output of the above code for the given file would be:"
    # 图像数据形状: (768, 900)
    # 图像数据类型: uint8

    # 元数据：
    # ImageWidth: 900  宽度为 900 像素
    # ImageLength: 768  高度为 768 像素
    # BitsPerSample: 8  以 8 位无符号整数存储，取值范围是 0 到 255  每个像素的位数为 8 位，即每个像素占用 1 字节。
    # Compression: 1   压缩方式为 1，表示没有压缩（COMPRESSION.NONE）
    # PhotometricInterpretation: 1 : 图像的光度解释为 PHOTOMETRIC.MINISBLACK，即最小值为黑色，这是灰度图像的常见表示方式
    # FillOrder: 1  : 填充顺序为 1，表示最低有效位在前（LSB）
    # DocumentName: /home/brown/data/nir_scene/resized/1024x768/field/0001_nir.tiff
    # # StripOffsets: (8, 8108, 16208, 24308, 32408, 40508, 48608, 56708, 64808, 72908, 81008, 89108, 97208, 105308, 113408, 121508, 129608, 137708, 145808, 153908, 162008, 170108, 178208, 186308, 194408, 202508, 210608, 218708, 226808, 234908, 243008, 251108, 259208, 267308, 275408, 283508, 291608, 299708, 307808, 315908, 324008, 332108, 340208, 348308, 356408, 364508, 372608, 380708, 388808, 396908, 405008, 413108, 421208, 429308, 437408, 445508, 453608, 461708, 469808, 477908, 486008, 494108, 502208, 510308, 518408, 526508, 534608, 542708, 550808, 558908, 567008, 575108, 583208, 591308, 599408, 607508, 615608, 623708, 631808, 639908, 648008, 656108, 664208, 672308, 680408, 688508)
    # Orientation: 1  : 图像的方向为 1，表示图像的顶部在上方，左侧在左边（标准方向）
    # SamplesPerPixel: 1  : 每个像素的样本数为 1，表示这是一个单通道图像（灰度图像）
    # RowsPerStrip: 9 : 每个条带包含的行数为 9 行。
    # # 这是一个元组，表示每个条带的字节数。由于没有压缩，每个条带的字节数是固定的
    # StripByteCounts: (8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 8100, 2700)
    # # 这是一个分数形式的分辨率值，表示每英寸的像素数。实际值需要计算：1207959552 / 16777216 ≈ 72，即分辨率为 72 DPI
    # XResolution: (1207959552, 16777216)
    # YResolution: (1207959552, 16777216)
    # PlanarConfiguration: 1  : 表示图像数据是按像素交错存储的（非平面配置
    # ResolutionUnit: 2  : 分辨率单位为 2，表示英寸（RESUNIT.INCH）
    # PageNumber: (0, 1)  : 表示这是第一页，总页数为 1
    # Software: ImageMagick 6.5.1-0 2009-08-27 Q16 OpenMP http://www.imagemagick.org  表示该图像文件是由 ImageMagick 软件生成的。

    # 其他信息：
    # 颜色模式: PHOTOMETRIC.MINISBLACK  表示这是一个灰度图像，最小值为黑色。
    # 压缩方式: COMPRESSION.NONE  表示图像数据没有经过压缩