# # 12.1 OOP教务管理系统
# # 采用面向对象的编程思想，完成教务管理系统的开发。教务管理系统可以管理在校学生的成绩信息，通过控制台菜单与用户交互，具体的功能如下：
# #     1. 添加学生成绩：根据输入的学生姓名、语文成绩、数学成绩、英语成绩，记录在系统中
# #         1.1 输入学生姓名、语文成绩、数学成绩、英语成绩
# #         1.2 检查学生姓名是否已存在, 如果学生不存在, 再添加 (存在则, 不添加)
# #         1.3 验证成绩范围（0-100分）
# #         1.4 创建学生对象并添加到系统
# #     2. 修改学生成绩：根据输入的学生姓名，修改对应的学生成绩
# #         2.1 输入要修改的学生姓名
# #         2.2 根据姓名查找该学生, 显示该生当前成绩信息
# #         2.3 输入新的语文、数学、英语成绩
# #         2.4 更新学生成绩数据
# #     3. 删除学生成绩：根据输入的学生姓名，删除对应的学生成绩
# #     4. 查询指定学生成绩：根据输入的学生姓名，查找对应的学生成绩，并输出
# #         4.1 输出格式为: "姓名：张三 | 语文：85 | 数学：90 | 英语：88 | 总分：263"
# #     5. 展示全部学生成绩：展示出系统中所有学生的成绩
#
# # 学生类
# class Student:
#     """
#     学生类
#     """
#
#     def __init__(self, name: str, chinese: int, math: int, english: int):
#         """
#         初始化学生
#         :param name: 名字
#         :param chinese: 语文成绩
#         :param math: 数学成绩
#         :param english: 英语成绩
#         """
#         self.name = name
#         self.chinese = chinese
#         self.math = math
#         self.english = english
#
#     def __str__(self):
#         return f"姓名: {self.name} | 语文：{self.chinese} | 数学：{self.math} | 英语：{self.english} | 总分：{self.chinese + self.math + self.english}"
#
#     def update_score(self, chinese=None, math=None, english=None):
#         self.chinese = chinese if chinese is not None else self.chinese
#         self.math = math if math is not None else self.math
#         self.english = english if english is not None else self.english
#
#
# class EduManagement:
#     system_version = "1.0"
#     system_name = "教务管理系统"
#
#     def __init__(self):
#         self.student_dict: dict[str, Student] = {}
#
#     # 1. 添加学生成绩：根据输入的学生姓名、语文成绩、数学成绩、英语成绩，记录在系统中
#     #         1.1 输入学生姓名、语文成绩、数学成绩、英语成绩
#     #         1.2 检查学生姓名是否已存在, 如果学生不存在, 再添加 (存在则, 不添加)
#     #         1.3 验证成绩范围（0-100分）
#     #         1.4 创建学生对象并添加到系统
#     def add_student(self):
#         name = input("请输入学生姓名: ")
#         # 判断学生姓名是否存在, 如果存在, 则添加失败(不能重复添加)
#         if name in self.student_dict:
#             print("该学生已经存在, 添加失败!")
#             return
#         try:
#             chinese = int(input("请输入学生语文成绩: "))
#             math = int(input("请输入学生数学成绩: "))
#             english = int(input("请输入学生英语成绩: "))
#             if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
#                 stu = Student(name, chinese, math, english)
#                 self.student_dict[name] = stu
#                 print(f"{stu}添加成功~")
#             else:
#                 raise ValueError("请输入0-100的成绩")
#         except Exception as e:
#             raise ValueError("成绩输入错误:",e)
#
#
#
#     # 2. 修改学生成绩：根据输入的学生姓名，修改对应的学生成绩
#     #         2.1 输入要修改的学生姓名
#     #         2.2 根据姓名查找该学生, 显示该生当前成绩信息
#     #         2.3 输入新的语文、数学、英语成绩
#     #         2.4 更新学生成绩数据
#     def update_student(self):
#         name = input("请输入学生姓名: ")
#         # 判断学生姓名是否存在, 如果存不在, 则修改失败
#         if name not in self.student_dict:
#             print("该学生不存在, 修改失败!")
#             return
#         print(f"当前成绩: {self.student_dict[name]}")
#         try:
#             chinese = int(input("请输入学生语文成绩: "))
#             math = int(input("请输入学生数学成绩: "))
#             english = int(input("请输入学生英语成绩: "))
#             if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
#                 self.student_dict[name].update_score(chinese, math, english)
#                 print(f"成绩修改成功~")
#                 print(f"修改后的成绩: {self.student_dict[name]}")
#             else:
#                 raise ValueError("请输入0-100的成绩")
#         except Exception as e:
#             raise ValueError("成绩输入错误:",e)
#
#     # 3. 删除学生成绩：根据输入的学生姓名，删除对应的学生成绩
#     def del_student(self):
#         name = input("请输入学生姓名: ")
#         # 判断学生姓名是否存在, 如果存不在, 则删除失败
#         if name not in self.student_dict:
#             print("该学生不存在, 删除失败!")
#             return
#         del self.student_dict[name]
#         print("学生信息删除成功~")
#
#     # 4. 查询指定学生成绩：根据输入的学生姓名，查找对应的学生成绩，并输出
#     #         4.1 输出格式为: "姓名：张三 | 语文：85 | 数学：90 | 英语：88 | 总分：263"
#     def query_student(self):
#         name = input("请输入学生姓名: ")
#         # 判断学生姓名是否存在, 如果存不在, 则查询失败
#         if name not in self.student_dict:
#             print("未找到该学生!")
#             return
#         print(f"学生信息: {self.student_dict[name]}")
#
#     # 5. 展示全部学生成绩：展示出系统中所有学生的成绩
#     def list_student(self):
#         for name, stu in self.student_dict.items():
#             print(stu)
#
#     # 运行系统
#     def run(self):
#         print(f"欢迎使用教务管理系统 V{EduManagement.system_version}")
#         while True:
#             print()
#             print("# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #")
#             print("# 1.添加学生   2.修改学生   3.删除学生   4.查询指定学生   5.查询所有学生   6.退出系统  #")
#             print("# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #")
#             print()
#             choice = input("请选择要执行的操作, 输入1-6: ")
#             try:
#                 match choice:
#                     case "1":
#                         self.add_student()
#                     case "2":
#                         self.update_student()
#                     case "3":
#                         self.del_student()
#                     case "4":
#                         self.query_student()
#                     case "5":
#                         self.list_student()
#                     case "6":
#                         print("退出系统~")
#                         break
#                     case _:
#                         raise ValueError("没有你要的操作~")
#             except Exception as e:
#                 print("教务管理系统操作出错:",e)
#
# if __name__ == "__main__":
#     edu=EduManagement()
#     edu.run()

# # 12.2 OOP购物车管理系统
# #
# # 采用面向对象的编程思想，开发一个购物车管理系统(ShoppingCart)，实现商品(Goods)信息的添加、修改、删除、查询功能。系统使用自定义对象存储商品数据，通过控制台菜单与用户交互。具体功能如下：
# #
# # 1.添加购物车：用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
# #
# # 2.修改购物车：要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
# #
# # 3.删除购物车：要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
# #
# # 4.查询购物车：将购物车中的商品信息展示出来，格式为："商品名称: xxx, 商品价格: xxx, 商品数量: xxx"。
# #
# # 5.退出购物车
#
# class Goods:
#     def __init__(self,name:str,price:float,num:int):
#         """
#         初始化商品
#         :param name: 商品名称
#         :param price: 商品价格
#         :param num: 商品数量
#         """
#         self.name = name
#         self.price = price
#         self.num = num
#     def update_goods(self,price=None,num=None):
#         self.price = price if price is not None else self.price
#         self.num = num if num is not None else self.num
#     def __str__(self):
#         return  f"商品名称: {self.name}, 商品价格: {self.price}, 商品数量: {self.num}"
# class ShoppingCart:
#     """
#     购物车管理系统
#     Attributes:
#         goods_dict (dict[str,Goods]): 商品字典
#     """
#     system_version = "1.0"
#     system_name = "购物车管理系统"
#     def __init__(self):
#         self.goods_dict:dict[str,Goods] = {}
#     # 1.添加购物车：用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
#     def add_goods(self):
#         name=input("请输入商品名称:")
#         if name in self.goods_dict:
#             print("该商品已经存在,添加失败!")
#             return
#         price=float(input("请输入商品价格:"))
#         num=int(input("请输入商品数量:"))
#         if num<0:
#             raise ValueError("商品数量不能为负数")
#         goods = Goods(name,price,num)
#         self.goods_dict[name] = goods
#         print("商品添加成功")
#     # 2.修改购物车：要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
#     def update_goods(self):
#         name = input("请输入商品名称:")
#         if name not in self.goods_dict:
#             print("该商品不存在,修改失败!")
#             return
#         print("修改前是商品信息:",self.goods_dict[name])
#         price = float(input("请输入商品价格:"))
#         num = int(input("请输入商品数量:"))
#         if num<0:
#             raise ValueError("商品数量不能为负数")
#         goods = self.goods_dict[name]
#         goods.update_goods(price,num)
#         print("商品修改成功!")
#         print("修改后的商品:",self.goods_dict[name])
#     # 3.删除购物车：要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
#     def del_goods(self):
#         name = input("请输入商品名称:")
#         if name not in self.goods_dict:
#             print("该商品不存在,删除失败!")
#             return
#         del self.goods_dict[name]
#         print("商品删除成功!")
#     # 4.查询购物车：将购物车中的商品信息展示出来，格式为："商品名称: xxx, 商品价格: xxx, 商品数量: xxx"。
#     def query_goods(self):
#         for name,goods in self.goods_dict.items():
#             print(goods)
#     # 运行系统
#     def run(self):
#         print(f"欢迎使用购物车管理系统 V{ShoppingCart.system_version}")
#         while True:
#             print()
#             print("# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #")
#             print("# 1.添加购物车      2.修改购物车     3.删除购物车     4.查询购物车     5.退出系统    #")
#             print("# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #")
#             print()
#             choice = input("请选择要执行的操作, 输入1-5: ")
#             try:
#                 match choice:
#                     case "1":
#                         self.add_goods()
#                     case "2":
#                         self.update_goods()
#                     case "3":
#                         self.del_goods()
#                     case "4":
#                         self.query_goods()
#                     case "5":
#                         print("退出系统~")
#                         break
#                     case _:
#                         raise ValueError("没有你要的操作~")
#             except Exception as e:
#                 print("购物车管理系统操作出错:",e)
#
# if __name__ == "__main__":
#     shopping_cart=ShoppingCart()
#     shopping_cart.run()



class ClassTest1:
    a1=10
    def __init__(self,a2):
        self.a2=a2
    def change_a1(self,a1):
        ClassTest1.a1=a1
    def __str__(self):
        return f"a1:{ClassTest1.a1} a2:{self.a2}"
if __name__ == "__main__":
    temp=ClassTest1(10)
    temp.change_a1(5)
    temp2=ClassTest1(20)
    temp2.change_a1(15)
    print("temp:",temp)
    print("temp2:",temp2)




# ==================== 【AI批改 12-09｜12.1/12.2 错题·update方法三元表达式写反】 ====================
# 错因：self.chinese = chinese if chinese is None else self.chinese 逻辑颠倒——
#   传入新成绩85时走else→self.chinese不变（修改失效）；不传(None)时反而把成绩清成None！
# 12.2的Goods.update_goods同样问题。请12-10缓冲时段重做这两个方法（先注释本答案块）：
# 正确写法（三选一）：
#   if chinese is not None:
#       self.chinese = chinese
#   或 self.chinese = self.chinese if chinese is None else chinese
#   或 self.chinese = chinese if chinese is not None else self.chinese
# 记忆口诀：判断的是「参数 is not None」才赋值，不是「参数 is None」。
# 亮点保留：dict[str,Student]存储(O(1)查找)、类型注解+Docstring、ClassTest1类属性共享实验均优秀。
