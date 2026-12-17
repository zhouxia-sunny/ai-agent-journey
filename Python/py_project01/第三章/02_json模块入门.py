import json

# # 写入json数据文件
# user = {
#     "name": "涛哥",
#     "age": 18,
#     "gender": "男",
#     "hobbies": ["reading", "swimming"]
# }
# with open("data/user.json", "w", encoding="utf-8") as f:
#     # ensure_ascii: 默认为True, 确保所有的数据输出的数据都是ascii编码(非ASCII码会进行转义); False, 非ASCII码保留原样输出
#     # indent: 会在输出的json数据中添加缩进(格式化)
#     json.dump(user, f, ensure_ascii=False, indent=2)
#
#
# # 读取json数据文件
# with open("data/user.json", "r", encoding="utf-8") as f:
#     user = json.load(f)
#     print(user)
#     print(type(user))


# json直接转换为自定义对象
# 写入json数据文件
user = {
    "name": "yxy1",
    "age": 18,
    "gender": "男",
    "hobbies": ["reading", "swimming"]
}

with open("data/user.json", "w", encoding="utf-8") as f:
    # ensure_ascii: 默认为True, 确保所有的数据输出的数据都是ascii编码(非ASCII码会进行转义); False, 非ASCII码保留原样输出
    # indent: 会在输出的json数据中添加缩进(格式化)
    # json.dump(user,f, ensure_ascii=False, indent=2)
    json_str= json.dumps(user, ensure_ascii=False, indent=2)
    f.write(json_str)
    print(json_str)
class User:
    def __init__(self, name,age,gender,hobbies):
        self.name = name
        self.age = age
        self.gender = gender
        self.hobbies = hobbies
    def __str__(self):
        return f"姓名:{self.name} 年龄:{self.age} 性别:{self.gender} 爱好:{self.hobbies}"

# json转对象数据,转换方法
def json_to_user(dct):
    return User(**dct)

with open("data/user.json","r",encoding="utf-8") as f:
    # user_obj = json.load(f,object_hook=json_to_user)
    print(user)
    user_obj=json.loads(str(user).replace("'",'"'), object_hook=json_to_user)
    print(type(user_obj))
    print(str(user_obj))
# 【AI批改 12-11｜小bug】__str__ 中「性别」与「爱好」字段写反了：
# 当前: return f"姓名:{self.name} 年龄:{self.age} 性别:{self.hobbies} 爱好:{self.gender}"
# 正确: return f"姓名:{self.name} 年龄:{self.age} 性别:{self.gender} 爱好:{self.hobbies}"
# 请12-14顺手修正（02与2.1两处）。另：2.1中Player("yxy","18",...)的age传了字符串，建议传int 18。
