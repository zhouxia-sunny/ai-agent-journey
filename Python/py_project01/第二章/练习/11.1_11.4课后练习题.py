# # 11.1定义一个函数，根据传入的分数，计算对应的分数等级并返回。
# # •分数 >= 90：A
# # •分数 >= 75：B
# # •分数 >= 60：C
# # •分数 < 60：D
# def grade_level(score:int):
#     """
#     计算对应的分数等级
#     :param score: 分数
#     :return: 等级
#     """
#     if score >= 90:
#         return "A"
#     elif score >= 75:
#         return "B"
#     elif score >= 60:
#         return "C"
#     else:
#         return "D"
# score=int(input("请输入分数:"))
# print(grade_level(score))

# # 11.2定义一个函数，用于判断一个字符串是否是回文串，返回bool值。
# # •把字符串反转，如果和原字符串相同，就是回文串。（如："level"，"radar"，"黄山落叶松叶落山黄"）
# def is_palindrome(str:str)->bool:
#     """
#     判断一个字符串是否是回文串
#     :param str: 字符串
#     :return: 是否是回文字
#     """
#     for i in range((len(str)//2)+1):
#         if str[i] != str[-i-1]:
#             return False
#     return True
# palindrome_str=input("请输入一个字符串:")
# if is_palindrome(palindrome_str):
#     print("是回文字")
# else:
#     print("不是回文字")

# 11.3定义一个函数：完成时间转换功能，将传入的秒转换为小时、分钟、秒。
# def time_conversion(time_seconds):
#     """
#     将秒转换为小时、分钟、秒
#     :param time_seconds: 秒
#     :return: 小时、分钟、秒
#     """
#     hours=time_seconds//(60*60)
#     minutes=(time_seconds%(60*60))//60
#     seconds=time_seconds%60
#     return hours,minutes,seconds
# time_seconds = int(input("请输入要转换的秒:"))
# print(time_conversion(time_seconds))

# # 11.4 定义一个函数：根据传入的三角形三个边的边长，判定三角形的类型（等边、等腰、普通，或者不能构成三角形）。
# def types_triangles(edge1:float, edge2:float, edge3:float):
#     if edge1+edge2<=edge3 or edge1+edge3<=edge2 or edge2+edge3<=edge1:
#         print("不能构成三角形")
#     elif edge1==edge2==edge3:
#         print("等边三角形")
#     elif edge1==edge2 or edge3==edge2 or edge3==edge1:
#         print("等腰三角形")
#     else:
#         print("普通三角形")
# edge1=float(input("请输入三角形第一条边:"))
# edge2=float(input("请输入三角形第二条边:"))
# edge3=float(input("请输入三角形第三条边:"))
# types_triangles(edge1,edge2,edge3)

# ==================== 【AI批改 12-07｜11.4 错题·正确答案与边界修正】 ====================
# 错因：判断"不能构成三角形"用了 < ，但两边之和【等于】第三边时同样不能构成三角形（三点共线退化），必须用 <=
# 反例：输入 1, 2, 3 时你的代码会误判为"普通三角形"
# 【错题重做】请于12-08先独立重写11.4（可暂时注释本答案块），再对照下方正确答案：
# def types_triangles(edge1: float, edge2: float, edge3: float):
#     if edge1 + edge2 <= edge3 or edge1 + edge3 <= edge2 or edge2 + edge3 <= edge1:
#         print("不能构成三角形")
#     elif edge1 == edge2 == edge3:
#         print("等边三角形")
#     elif edge1 == edge2 or edge1 == edge3 or edge2 == edge3:
#         print("等腰三角形")
#     else:
#         print("普通三角形")
# 另（规范非错误）：11.2 的参数名 str 会遮蔽内置类型，建议改名 s——与之前 list 同理

# 【AI复核 12-09】✓ 11.4重做通过：<= 边界已修正，与正确答案一致，此题闭环。
