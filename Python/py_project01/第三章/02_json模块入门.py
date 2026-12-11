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
    json.dump(user, f, ensure_ascii=False, indent=2)
class User:
    def __init__(self, name,age,gender,hobbies):
        self.name = name
        self.age = age
        self.gender = gender
        self.hobbies = hobbies
    def __str__(self):
        return f"姓名:{self.name} 年龄:{self.age} 性别:{self.hobbies} 爱好:{self.gender}"

# json转对象数据,转换方法
def json_to_user(dct):
    return User(**dct)

with open("data/user.json","r",encoding="utf-8") as f:
    users = json.load(f,object_hook=json_to_user)
    print(type(users))
    print(str(users))