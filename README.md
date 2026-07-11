# games

一个简单的“图片生成程序”示例（无需第三方依赖）。

## 功能
- 输入提示词（中文/英文皆可）
- 根据提示词生成可复现的程序化图片
- 输出为 `.ppm` 格式（多数图片软件可打开，或可再转换为 PNG）

## 使用方法
```bash
python3 image_generator.py "星空下的山脉" -W 640 -H 360 -o mountain.ppm
```

运行后会在当前目录生成 `mountain.ppm`。

## 可选：转换为 PNG（若系统安装了 ImageMagick）
```bash
convert mountain.ppm mountain.png
```
