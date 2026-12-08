# # 自定义模块导入方法与内置模块导入方式一样,自定义模块名字就是文件名字
# # 1.导入模块
# # 方式一 直接导入模块 import 模块名 --->调用方式:模块名.功能名
# import  my_fun
# my_fun.log_separator1()
#
# # 方式二 别名导入模块 import 模块名 as 别名--->调用方式:别名.功能名
# import  my_fun as fun
# fun.log_separator2()
#
# # 2.导入模块功能
# # 方式一 from 模块名 import 功能名 --->调用方式:功能名
# from  my_fun import NAME
# print(NAME)
#
# # 方式二 from 模块名 import 功能名 as 别名 --->调用方式:别名
# from  my_fun import log_separator2 as log_s
# log_s()
#
# # 方式三 导入所有功能(特殊变量__all__里控制import *时导入哪些功能):from 模块名 import * --->调用方式:功能名
# from  my_fun import *
# # log_separator2() 不可以调用,因为my_fun的__all__变量里没有包含log_separator2
# log_separator1()
#
# # 方式四 导入多个指定功能:from 模块名 import 功能1,功能2功能3... --->调用方式:功能名
# from  my_fun import log_separator1,log_separator2,NAME
# log_separator1()
# log_separator2()
# print(NAME)