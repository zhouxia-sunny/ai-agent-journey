# #1.字面量与变量
# # 1.1现有三个变量，分别为：a = 100，b = 200，c = 300，
# # 现需要将这三个变量值进行交换，
# # 将a,b,c的值分别赋值给c,a,b，并将其输出到控制台。
#
# a=100
# b=200
# c=300
# temp1=a
# a=b
# temp2=c
# c=temp1
# b=temp2
# print(f'a={a},b={b},c={c}')

# # 2.输入与输出
# # 2.1实现计算器功能
# # 需求：根据用户输入的两个数字，计算两个数之和，并将其输出到控制台。
# num1=int(input("请输入第一个数:"))
# num2=int(input("请输入第二个数:"))
# print(f"{num1}+{num2}=",num1+num2)
#


# # 3.运算符
# # 3.1 计算输入的三个整数的平均数
# num1=int(input("请输入第一个数:"))
# num2=int(input("请输入第二个数:"))
# num3=int(input("请输入第三个数:"))
# print(f"{num1}|{num2}|{num3}的平均数为:{(num1+num2+num3)/3}")

## 3.2要求输入梯形的上底、下底、高，然后计算梯形的面积
# num1=int(input("请输入梯形的上底:"))
# num2=int(input("请输入梯形的下底:"))
# num3=int(input("请输入梯形的高:"))
# print("梯形面积为:",(num1+num2)*num3*0.5)

## 3.3要求输入圆的半径，然后计算圆的周长和面积 (周长: 2πr，面积：πr²)
# import math
# raduis=float(input("请输入元的半径:"))
# print(f"圆的周长:{2*math.pi*raduis} 圆的面积:{math.pi*raduis**2}")

# # 3.4身体质量指数BMI的计算（BMI = 体重(kg) / 身高(m)²）
# # 输入体重(单位kg)
# # 输入身高(单位m)
# # 计算身体质量指数BMI并输出
# weight=float(input("请输入体重:"))
# height=float(input("请输入身高:"))
# print(f"身体质量指数BMI为:{weight/height**2}")

# # 4.条件判断
# # 4.1需求1： 根据用户输入的数字，判断该数字是奇数还是偶数。
# num=int(input("请输入需要判断的数字:"))
# if num%2==0:
#     print(f"{num}是偶数")
# else:
#     print(f"{num}是奇数")

# # 4.2需求2：根据用户输入的年龄，判断该用户是否已经成年（>=18，成年；否则，未成年）。
# age=int(input("请输入用户年龄:"))
# if age>=18:
#     print("成年")
# else:
#     print("未成年")

# # 4.3需求3：根据用户输入的数字，判断该数字是正数还是负数（不考虑0）。
# num=float(input("请输入数字:"))
# if num>=0:
#     print("正数")
# else:
#     print("负数")

# # 4.4需求4：根据用户输入的考试分数，判断该分数是否及格了（大于等于60就是及格了）。
# score=int(input("请输入考试分数:"))
# if score>=60:
#     print("及格")
# else:
#     print("不及格")

# # 4.5 根据输入的考试成绩，判断成绩等级。
# # •大于等于85分为优秀
# # •60-85分为及格
# # •否则就是不及格
# score=int(input("请输入考试分数:"))
# if score>=85:
#     print("优秀")
# elif score>=60:
#     print("及格")
# else:
#     print("不及格")

# # 4.6 购物折扣计算：根据输入的购物车的商品总额，以及如下的折扣规则，计算实际应付的金额。
# # •金额 >= 500: 8折
# # •300 <= 金额 < 500: 9折
# # •100 <= 金额 < 300: 95折
# # •金额 < 100: 无折扣
# price=float(input("请输入商品总额:"))
# if price>=500:
#     print("实际应付的金额:",price*0.8)
# elif price>=300:
#     print("实际应付的金额:",price*0.9)
# elif price>=100:
#     print("实际应付的金额:",price*0.95)
# else:
#     print("实际应付的金额:", price )


# # 4.7北京市居民年度用电电费计算：根据输入的用电度数，计算电费
# # •北京市居民电费采用阶梯电价计价方式，所谓阶梯电价是指按照用户消费的电量分段定价，用电价格随用电量增加呈阶梯状逐级递增的一种电价定价机制。
# # •阶梯电价规则：
# # •第一档：2880度以下，电费单价0.4883元/度
# # •第二档：2880-4800度，电费单价0.5383元/度
# # •第三档：4800度以上，电费单价0.7883元/度
# electricity_degree = int(input("请输入用电度数:"))
# q1=2879
# q2=4800
# price1=0.4883
# price2=0.5383
# price3=0.7883
# if electricity_degree < q1:#第一档：2880度以下 不包括2800
#     print("电费:",electricity_degree*price1)
# elif electricity_degree <= q2:#第二档：2880-4800度 包括4800
#     print("电费:",q1*price1+(electricity_degree-q1)*price2)
# else:
#     print("电费:",q1*price1+q2*price2+(electricity_degree-q2)*price3)

# # 5.模式匹配
# # 5.1请你编写一个游戏角色移动控制系统，根据玩家输入的不同指令，控制游戏角色执行相应的动作(输出控制台)。
# # 具体规则：
# # 玩家输入	对应动作
# # 上 / w /W	角色向上移动
# # 下 / s / S	角色向下移动
# # 左 / a / A	角色向左移动
# # 右 / d / D	角色向右移动
# # 跳 / " "(空格)	角色跳跃
# # 攻击 / j / J	角色发动攻击
# # 退出 / esc / ESC	角色退出游戏
# contr=input("请输入指令:")
# match contr:
#     case "上"|"w"|"W":
#         print("角色向上移动")
#     case "下"|"s"|"S":
#         print("角色向下移动")
#     case "左" | "a" | "A":
#         print("角色向左移动")
#     case "右" | "d" | "D":
#         print("角色向右移动")
#     case "跳" | " ":
#         print("色跳跃")
#     case "攻击" | "j" | "J":
#         print("角色发动攻击")
#     case "退出" | "esc" | "ESC":
#         print("角色退出游戏")
#     case _:
#         print("错误指令")

# # 6.循环
# # 6.1基于嵌套循环完成需求1：根据输入的直角边的边长，打印等腰直角三角形 （如下为直角边为5的等腰直角三角形）
# side=int(input("请输入直角边长:"))
# for i in range(1,side+1):
#     for j in range(1,i+1):
#         print("*",end="  ")
#     print()

# # 6.2基于嵌套循环完成需求2：根据输入的数字，打印对应的数字金字塔
# num=int(input("请输数字:"))
# for i in range(1,num+1):
#     for j in range(1,i+1):
#         print(j,end="  ")
#     print()

# # 6.3基于嵌套循环完成需求3：打印国际象棋棋盘
# side=8
# for i in range(1,side+1):
#     for j in range(1,side+1):
#         if i%2 == j%2:
#             print("⬛",end="")
#         else:
#             print("⬜",end="")
#     print()

# # 6.4需求：用户名密码登录，正确的用户名和密码为admin/666888 、zhangsan/123456、taoge/888666, 5次登录机会，输入错误五次，不允许再操作了。
# for i in range(1,6):
#     input_account=input("请输入用户名:")
#     input_password=input("请输入密码:")
#     match input_account, input_password:
#         case "admin","666888":
#             print("登录成功!")
#             break
#         case "zhangsan","123456":
#             print("登录成功!")
#             break
#         case "taoge","888666":
#             print("登录成功!")
#             break
#         case _:
#             print(f"登录失败,剩余{5-i}次机会")
#             continue
# else:
#     print("5次登录失败,不允许再操作了")
