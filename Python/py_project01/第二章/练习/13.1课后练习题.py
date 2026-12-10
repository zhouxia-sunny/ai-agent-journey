# # ## 13.面向对象高级
# #
# # ### 13.1 图书管理系统(OOP综合)
# #
# # 某社区图书馆需要开发一个简单的图书管理系统。系统需要支持会员登录、图书借阅、图书归还等功能。系统中有两种类型的会员：普通会员和VIP会员，他们的借书权限不同。你需要使用面向对象编程的思想，设计并实现这个图书管理系统。
# #
# # 核心功能：
# #
# # 1.会员登录：会员通过卡号和密码登录系统
# #
# # 2.借书：会员可以借阅库存中有余量的图书
# #
# # 3.还书：会员可以归还借阅的图书
# #
# # 4.查看我的借阅：展示当前会员已经借阅的图书列表
# #
# # 5.退出系统
# #
# # 借阅规则：
# #
# # 1.普通会员最多可借3本
# #
# # 2.VIP会员最多可借 6+VIP等级 本 （VIP等级，默认为1）
# #
# # 注意：
# #
# # 1.登录成功（卡号和密码均正确）后，才可以访问该系统
# #
# # 2.图书库存不足，或当前会员借书数量达到最大借书数量，不能再借新书
# import json
# from abc import ABC, abstractmethod
#
#
# # 书籍
# class Book:
#     def __init__(self, book_id, title, author, total_num):
#         """
#         初始化书籍
#         :param book_id: 编号
#         :param title: 标题
#         :param author: 作者
#         :param total_num: 数量
#         """
#         self.book_id = book_id
#         self.title = title
#         self.author = author
#         self.total_num = total_num
#         # 可用数量
#         self.__available_num = total_num
#
#     def borrow_book(self):
#         """
#         借阅书籍,可用数量减1
#         :return:是否借阅成功
#         """
#         if self.__available_num > 0:
#             self.__available_num -= 1
#             return True
#         return False
#
#     def return_book(self):
#         """
#         还书,可用数量+1
#         :return:
#         """
#         self.__available_num += 1
#     def get_available_num(self)->int:
#         """
#         获取可用数量
#         :return: 数量
#         """
#         return self.__available_num
#
#
# # 基础会员类
# class Member(ABC):
#     def __init__(self, member_id, name, password):
#         """
#         初始化会员
#         :param member_id: 卡号
#         :param name: 姓名
#         :param password: 密码
#         """
#         self.member_id = member_id
#         self.name = name
#         self.password = password
#         self.__borrow_book_list = []
#
#     # 借书
#     def borrow_book(self, book: Book):
#         """
#         借书
#         :param book: 要借的书
#         :return: 是否借阅成功
#         """
#         if len(self.__borrow_book_list) >= self.get_max_borrowed_book():
#             print("借阅失败，您的借阅数量已达到最大限制！")
#             return False
#         if book.borrow_book():
#             self.__borrow_book_list.append(book)
#             print(f"{self.name} 已成功借阅图书 {book.title}")
#             return True
#         else:
#             print(f"借阅失败，图书 {book.title} 已被借完！")
#             return False
#
#     def return_book(self, book: Book):
#         """
#         还书
#         :param book: 要还的书
#         :return:
#         """
#         if book in self.__borrow_book_list:
#             book.return_book()
#             self.__borrow_book_list.remove(book)
#             print(f"{self.name} 已成功归还图书 {book.title}")
#         else:
#             print(f"归还失败，您没有借阅图书 {book.title}")
#
#     def get_borrow_book_list(self):
#         """
#         获取借书列表
#         :return: 借书列表
#         """
#         return self.__borrow_book_list
#
#     # 获取会员最大借阅数量(需要在子类中实现)
#     @abstractmethod
#     def get_max_borrowed_book(self) -> int:
#         """
#         获取会员最大借阅数量
#         :return: 最大借阅数量
#         """
#         pass
#
#
# # 普通会员
# class NormalMember(Member):
#     def get_max_borrowed_book(self):
#         return 3
#
#
# # VIP会员
# class VIPMember(Member):
#     def __init__(self, member_id, name, password, vip_level=1):
#         super().__init__(member_id, name, password)
#         self.vip_level = vip_level
#
#     def get_max_borrowed_book(self):
#         return 6 + self.vip_level
#
#
# # 图书管理系统
# class LibrarySystem:
#     def __init__(self):
#         self.books: dict[str, Book] = {}
#         self.members: dict[str, Member] = {}
#         self.load_books()
#         self.load_members()
#         self.__current_member: Member | None = None  # 当前登录会员
#
#     def load_books(self):
#         """
#         加载 data/books.json 中的数据
#         :return:
#         """
#         with open("../data/books.json", "r", encoding="utf-8") as f:
#             books_data = json.load(f)
#             self.books = {book['编号']: Book(book['编号'], book['标题'], book['作者'], book['数量']) for book in
#                           books_data}
#         print("加载书籍数据成功！")
#
#     def load_members(self):
#         """
#         加载 data/members.json 中的数据
#         :return:
#         """
#         with open("../data/members.json", "r", encoding="utf-8") as f:
#             members_data = json.load(f)
#             for member in members_data:
#                 if member['卡号'].startswith('N'):
#                     self.members[member['卡号']] = NormalMember(member['卡号'], member['姓名'], member['密码'])
#                 elif member['卡号'].startswith('V'):
#                     self.members[member['卡号']] = VIPMember(member['卡号'], member['姓名'], member['密码'],
#                                                              1 if member['会员等级'] is None else member['会员等级'])
#             else:
#                 print("加载会员数据成功！")
#
#     def login(self):
#         """
#         登录
#         :return:
#         """
#         while True:
#             member_id = input("请输入会员卡号:")
#             member_password = input("请输入会员密码:")
#             if member_id not in self.members:
#                 print("登录失败,会员卡号不存在!")
#                 continue
#             member = self.members[member_id]
#             if member.password != member_password:
#                 print("登录失败,密码错误!")
#                 continue
#             self.__current_member = member
#             print(f"登录成功,欢迎您,{self.__current_member.name}")
#             return True
#
#     def borrow_book(self):
#         """
#         借书
#         :return:
#         """
#         print("【图书列表:】")
#         for book in self.books.values():
#             print(f"编号: {book.book_id}, 标题: {book.title}, 作者: {book.author}, 总数: {book.total_num}, 可用: {book.get_available_num()}")
#
#         book_id = input("请输入要借阅的图书编号")
#         if book_id not in self.books:
#             print("借阅失败，图书编号不存在！")
#             return
#         self.__current_member.borrow_book(self.books[book_id])
#
#     def return_book(self):
#         """
#         还书
#         :return:
#         """
#         self.show_books()
#         book_id = input("请输入要还的图书编号")
#         if book_id not in self.books:
#             print("还书失败，图书编号不存在！")
#             return
#         self.__current_member.return_book(self.books[book_id])
#
#     def show_books(self):
#         """
#         显示已经借阅的图书列表
#         :return:
#         """
#         print("【已经借阅的图书列表:】")
#         books = self.__current_member.get_borrow_book_list()
#         if len(books) == 0:
#             print("您没有借阅任何图书！")
#             return
#
#         for book in self.__current_member.get_borrow_book_list():
#             print(f"编号: {book.book_id}, 标题: {book.title}")
#
#     def run(self):
#         if not self.login():
#             return
#         while True:
#             print("\n1. 借阅图书")
#             print("2. 归还图书")
#             print("3. 查看借阅")
#             print("4. 退出系统")
#
#             choice = input("请选择操作(1-4): ")
#             match choice:
#                 case "1":
#                     self.borrow_book()
#                 case "2":
#                     self.return_book()
#                 case "3":
#                     self.show_books()
#                 case "4":
#                     print("退出系统")
#                     break
#                 case _:
#                     print("无效的选项，请重新选择！")
#
#
# if __name__ == "__main__":
#     lib = LibrarySystem()
#     lib.run()



# ==================== 【AI批改 12-10｜13.1 边界bug：编号不存在时缺return】 ====================
# 借书 borrow_book() 与还书 return_book() 中：
#   if book_id not in self.books:
#       print("借阅失败，图书编号不存在！")
# 之后没有 return，会继续执行 self.books[book_id] → 直接抛 KeyError！
# 请12-11缓冲重做这两处（先注释本答案块），正确写法：
#   if book_id not in self.books:
#       print("借阅失败，图书编号不存在！")
#       return          # ← 必须提前返回
#   self.__current_member.borrow_book(self.books[book_id])
# 还书同理。另建议：菜单调用借还书前判断 __current_member 是否为None（未登录提示）。
# 其余评价：ABC抽象方法/普通与VIP多态/json加载/私有属性/Member|None注解均优秀，12.1/12.2的update已重做正确✓

# 【AI复核 12-11】✓ 13.1闭环：借书/还书编号不存在已加return，show_books空列表return、run()登录守卫均已补上，修复到位。
