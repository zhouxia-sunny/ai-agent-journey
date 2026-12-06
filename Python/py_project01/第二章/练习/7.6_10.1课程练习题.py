# # 7.6 .输入一个字符串, 判断该字符串是否是回文(两边对称) 。
# # •黄山落叶松叶落山黄
# # •上海自来水来自海上
# input_str=input("请输入一个字符串：")
# for i in range(0,(len(input_str)//2)+1):
#     if(input_str[i]!=input_str[-i-1]):
#         print(f"{input_str}不是回文")
#         break
# else:
#     print(f"{input_str}是回文")
import math

# # 7.7将用户输入的10个字符串, 反转后全部转换为大写, 然后记录在列表中, 最后将列表内容，遍历输出出来。
# input_str=input("请输入一个字符串：")
# input_str=input_str[-1::-1]
# input_str=input_str.upper()
# str_list=[*input_str]
# for i in str_list:
#     print(i,end="")

# 8.元组
# 9.集合
# 10.字典
# 10.1 教务管理系统
# 开发一个教务管理系统，在该系统中可以维护和管理学员的成绩信息，具体需求如下：
# 1.添加学生信息：根据提示录入学生姓名、语文、数学、英语成绩，录入完成保存到系统中。
# 2.修改学生信息：要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
# 3.删除学生信息：要求输入要删除的学生姓名，根据姓名删除学生信息。
# 4.查询学生信息：要求输入要查询的学生姓名，根据姓名查询学生信息并输出。
# 5.列出所有学生：遍历所有学生信息并输出。
# 6.统计班级成绩：统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名。
# 7.退出系统。
student_information_system_hand="""
#  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  
#   1.添加学生信息 2.修改学生信息 3.删除学生信息 4.查询学生信息 5.列出所有学生 6.统计班级成绩 7.退出系统    #
#  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  #  
"""
students_infos={}
while True:
    print(student_information_system_hand)
    opcode_input=input("请选择要执行的操作（1-7）：")
    match opcode_input:
        case "1":# 1.添加学生信息：根据提示录入学生姓名、语文、数学、英语成绩，录入完成保存到系统中
            student_name=input("请输入学生姓名:")
            if student_name in students_infos:
                print(f"{student_name}已经录入")
                continue
            student_chinese=int(input("请输入语文成绩:"))
            student_math=int(input("请输入数学成绩:"))
            student_english=int(input("请输入英语成绩:"))
            students_infos[student_name]={"chinese":student_chinese,"math":student_math,"english":student_english}
            print(f"添加【{student_name}】成功!")
        case "2":# 2.修改学生信息：要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
            student_name = input("请输入学生姓名:")
            if student_name not in students_infos:
                print(f"{student_name}还没有录入")
                continue
            student=students_infos[student_name]
            student["chinese"] = int(input("请输入语文成绩:"))
            student["math"] = int(input("请输入数学成绩:"))
            student["english"] = int(input("请输入英语成绩:"))
            students_infos[student_name]=student
            print(f"修改【{student_name}】成功!")
        case "3":# 3.删除学生信息：要求输入要删除的学生姓名，根据姓名删除学生信息。
            student_name = input("请输入学生姓名:")
            if student_name not in students_infos:
                print(f"{student_name}还没有录入")
                continue
            del students_infos[student_name]
            print(f"删除【{student_name}】成功!")
        case "4":# 4.查询学生信息：要求输入要查询的学生姓名，根据姓名查询学生信息并输出
            student_name = input("请输入学生姓名:")
            if student_name not in students_infos:
                print(f"{student_name}还没有录入")
                continue
            student=students_infos[student_name]
            print(f"姓名:{student_name} 语文:{student["chinese"]} 数学:{student["math"]} 英语:{student["english"]}")
        case "5":# 5.列出所有学生：遍历所有学生信息并输出。
            for student_name,student in students_infos.items():
                print(f"姓名:{student_name} 语文:{student["chinese"]} 数学:{student["math"]} 英语:{student["english"]}")
        case "6":# 6.统计班级成绩：统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名。
            grad_chinese_dic={k:v["chinese"] for k,v in students_infos.items()}
            grad_math_dic ={k:v["math"] for k,v in students_infos.items()}
            grad_english_dic = {k:v["english"] for k,v in students_infos.items()}
            chinese_max=max(grad_chinese_dic.items(),key=lambda x:x[1])
            chinese_min=min(grad_chinese_dic.items(),key=lambda x:x[1])
            chinese_average=sum(grad_chinese_dic.values())/len(grad_chinese_dic.values())
            math_max=max(grad_math_dic.items(),key=lambda x:x[1])
            math_min=min(grad_math_dic.items(),key=lambda x:x[1])
            math_average=sum(grad_math_dic.values())/len(grad_math_dic.values())
            english_max=max(grad_english_dic.items(),key=lambda x:x[1])
            english_min=min(grad_english_dic.items(),key=lambda x:x[1])
            english_average=sum(grad_english_dic.values())/len(grad_english_dic.values())
            print(f"语文 最高分:学员_{chinese_max[0]} 分数_{chinese_max[1]}  最低分:学员_{chinese_min[0]} 分数_{chinese_min[1]}  平均分:{chinese_average:.1f}")
            print(f"数学 最高分:学员_{math_max[0]} 分数_{math_max[1]}  最低分:学员_{math_min[0]} 分数_{math_min[1]}  平均分:{math_average:.1f}")
            print(f"英语 最高分:学员_{english_max[0]} 分数_{english_max[1]}  最低分:学员_{english_min[0]} 分数_{english_min[1]}  平均分:{english_average:.1f}")
        case "7":# 7.退出系统。
            print("已退出系统!")
            break
        case _:
            print("非法操作，请重新输入！")



