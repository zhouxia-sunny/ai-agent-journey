# 第三章
# # 2.json转换
# #### 2.1 User对象与json之间的转换
#
# •将User对象转换为json,保存到data/user_name.json
#
# •将data/user_name.json里的内容加载成User对象
#
import json
# 自定义编码器
class CustomJSONEncoder(json.JSONEncoder):
    def default(self, obj):
        if hasattr(obj, "__dict__"):
            return obj.__dict__
        return super().default(obj)


class Player:
    def __init__(self, name,age,gender,hobbies):
        self.name = name
        self.age = age
        self.gender = gender
        self.hobbies = hobbies
    def __str__(self):
        return f"姓名:{self.name} 年龄:{self.age} 性别:{self.gender} 爱好:{self.hobbies}"


def write(user:Player,path):
    with open(path,'w',encoding='utf-8') as f:
        json.dump(user,f, ensure_ascii=False, indent=4,cls=CustomJSONEncoder)
def json_to_user(json_data):
    return Player(**json_data)

def read(path):
    with open(path, 'r',encoding='utf-8') as f:
        return json.load( f,object_hook=json_to_user)
if __name__ == "__main__":
    user=Player("yxy","18","男",["reading", "swimming"])
    write(user,f"../data/user_{user.name}.json")
    user_new=read(f"../data/user_{user.name}.json")
    print(user_new)
    user_new.name="zhou"
    user_new.age=16
    user_new.gender="女"
    write(user_new,f"../data/user_{user_new.name}.json")
    user_new = read(f"../data/user_{user_new.name}.json")
    print(user_new)
    print(user)





# 【AI批改 12-11｜小bug】__str__ 中「性别」与「爱好」字段写反了：
# 当前: return f"姓名:{self.name} 年龄:{self.age} 性别:{self.hobbies} 爱好:{self.gender}"
# 正确: return f"姓名:{self.name} 年龄:{self.age} 性别:{self.gender} 爱好:{self.hobbies}"
# 请12-14顺手修正（02与2.1两处）。另：2.1中Player("yxy","18",...)的age传了字符串，建议传int 18。
