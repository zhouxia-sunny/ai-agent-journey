# 常见数据类型 ---> type() 获取指定的字面量或变量的类型,传入数据,返回类型
# print("Hello Python")
# print(type("Hello Python"))#str
# print(type(10))#int
# print(type(10.0))#float
# print(type(True))#bool
# print(type(False))#bool
# print(type(None))#NoneType
# num=-100
# v_type=type(num)
# print(v_type)#int
# print(type(v_type))#type

# # 常见数据类型 ---> isinstance(数据, 类型) --> bool值 --> 判定数据是否是指定的类型, 如果是: True, 否则: False
# num=2026
# print(isinstance(num,int))#True
# print(isinstance(num,float))#False
# print(isinstance(num,bool))#False

# 字符串
# 定义字符串的三种方式
# s1="双引号定义"
# s2='单引号定义'
# s3='''
#     三个
#     单引号'
# 可以
# 多行
# 输出
# 不必转义
# '''
# s4="""
# 三个
# 双引号"
#     可以多行输出
#     不必转义
# """
# print(s1)
# print(s2)
# print(s3)
# print(s4)

# 定义字符串 ---> It's very good
# 转义字符 \' \"  \n  \t
# msg = 'It\'s very good'
# print(msg)
#
# msg2 = "It's very good"
# print(msg2)
#
# msg3 = "Hello 的意思就是 \"您好\""
# print(msg3)
#
# msg4 = 'Hello 的意思就是 \"您好\"'
# print(msg4)
#
# print("\t欢迎大家进入到Python课程的学习!\n\t大家记得一键三连哦 ~")  # \n 换行   \t  按了Tab缩进




# 字符串拼接
# s1 = "人生苦短" "我用Python" ", OK"
# print(s1)
#
# msg1 = "人生苦短"
# msg2 = "我用Python"
# print("周叔说: " + msg1 + " , " + msg2)

# 案例: ---> str(int数字) ---> 将int类型的数字转为字符串
# name = "仙女"
# age = 18
# pro = "软件工程"
# hobby = "Python、Java"
# print("大家好, 我是" + name + ", 今年" + str(age) + "岁, 学习的专业是" + pro + ", 爱好 " + hobby)



# 字符串格式化 --> 方式一:  %s 占位符
# name = "仙女"
# age = 18
# pro = "软件工程"
# hobby = "Python、C#"
# print("大家好, 我是 %s , 今年 %s 岁, 学习的专业是 %s , 爱好 %s" % (name, age, pro, hobby))


# 字符串格式化 --> 方式二:  f".. {变量名/表达式} .."  -----> 推荐方式
# name = "涛哥"
# age = 18
# pro = "软件工程"
# hobby = "Python、Java"
# print(f"大家好, 我是 {name} , 今年 {age} 岁, 学习的专业是 {pro} , 爱好 {hobby}")
# print(f"大家好, 我是 {name} , 明年 {age+1} 岁, 学习的专业是 {pro} , 爱好 {hobby}")










