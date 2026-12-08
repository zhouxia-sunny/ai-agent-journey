# 1.导入模块
# # 方式一 直接导入模块 import 模块名 --->调用方式:模块名.功能名
# import  random
# for i in range(10):
#     print(random.randint(1,2))

# # 方式二 别名导入模块 import 模块名 as 别名--->调用方式:别名.功能名
# import  random as rd
# for i in range(10):
#     print(rd.randint(1,2))

# 2.导入模块功能
# # 方式一 from 模块名 import 功能名 --->调用方式:功能名
# from  random import randint
# for i in range(10):
#     print(randint(1,2))

# # 方式二 from 模块名 import 功能名 as 别名 --->调用方式:别名
# from  random import randint as rand
# for i in range(10):
#     print(rand(1,2))

# # 方式三 导入所有功能(特殊变量__all__里控制import *时导入哪些功能):from 模块名 import * --->调用方式:功能名
# from  random import *
# for i in range(10):
#     print(randint(1,2))

# # 方式四 导入多个指定功能:from 模块名 import 功能1,功能2功能3... --->调用方式:功能名
# from  math import pi,sin,cos
# print(sin(30))
# print(cos(30))
# print(pi)
