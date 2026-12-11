# # # 读文件
# #
# # # 1. 打开文件
# # 相对位置
# # f=open("data/望庐山瀑布.txt", "r", encoding="utf-8")
# # 绝对位置
# # f=open("D:\\AI Agent学习\\学习计划\\学习练习\\ai-agent-journey\\Python\\py_project01\\第三章\\data\\望庐山瀑布.txt", "r", encoding="utf-8")
# # import pathlib
# # 使用pathlib
# # f=open(pathlib.Path("data/望庐山瀑布.txt"), "r", encoding="utf-8")
# # 2. 读取文件内容
# content=f.read()
# print(content)# 读取所有内容
# print(f)# 读取open返回类型
#
# # 在文本模式中，seek() 的使用受到严格限制。通常只允许：
# # whence=0 (绝对位置) 且 cookie 必须是 tell() 之前返回的值。
# # whence=2 (文件末尾) 且 cookie=0。
# # whence=0 且 cookie=0 (回到文件开头)。
# f.seek(0,0)#从文件头开始
# content_lines=f.readlines()# 返回行列表
# for line in content_lines:
#     print(line.rstrip())
#
#
# f.seek(0,0)
# # 一行一行读取
# for line in f:
#     print(line.rstrip())
# # # 3. 关闭文件
# f.close()
#
# # 写文件
# # 1. 打开文件
# f = open("data/静夜思.txt", "w", encoding="utf-8")
#
# # 2. 写入文件内容
# f.write("静夜思(李白)\n\n")
# f.write("窗前明月光，\n")
# f.write("疑是地上霜。\n")
# f.write("举头望明月，\n")
# f.write("低头思故乡。\n")
#
# # 3. 关闭文件
# f.close()
#
# # ============================== 释放资源 方式一 ===================================
# # 写文件
# # # 1. 打开文件
# f = open("data/静夜思.txt", "w", encoding="utf-8")
#
# try:
#     # 2. 写入文件内容
#     f.write("静夜思(李白)\n\n")
#     f.write("窗前明月光，\n")
#     i = 1 / 0
#     f.write("疑是地上霜。\n")
#     f.write("举头望明月，\n")
#     f.write("低头思故乡。\n")
# finally:
#     print("关闭文件")
#     # 3. 关闭文件
#     f.close()
#
# # ============================== 释放资源 方式二 (最佳实践) ===================================
# # 写文件
# # 1. 打开文件
# with open("data/静夜思.txt", "w", encoding="utf-8") as f:
#     # 2. 写入文件内容
#     f.write("静夜思(李白)\n\n")
#     f.write("窗前明月光，\n")
#     f.write("疑是地上霜。\n")
#     f.write("举头望明月，\n")
#     f.write("低头思故乡。\n")
#
# import datetime
# print(datetime.datetime.now())


# from pathlib import Path
# # 便捷读写‌（适合小文件）
# # 读
# # 相对路径
# content=Path("data/望庐山瀑布.txt").read_text(encoding='utf-8')
# print(content)
# # 绝对路径1 windows
# content=Path(r"D:\AI Agent学习\学习计划\学习练习\ai-agent-journey\Python\py_project01\第三章\data\望庐山瀑布.txt").read_text(encoding='utf-8')
# print(content)
# # 绝对路径2 windows
# content=Path("D:\\AI Agent学习\\学习计划\\学习练习\\ai-agent-journey\\Python\\py_project01\\第三章\\data\\望庐山瀑布.txt").read_text(encoding='utf-8')
# print(content)
# # 写 路径原则与读一样
# Path("data/静夜思.txt").write_text(
#     """
# 静夜思(李白)(便捷读写)
#
# 窗前明月光，
# 疑是地上霜。
# 举头望明月，
# 低头思故乡。
#     """,
#     encoding='utf-8')
