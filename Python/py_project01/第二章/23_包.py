# 1. 从包导入模块
# 方式一:导入指定模块 import 包名.模块名 -->--->调用方式:包名.模块名.功能名
import utils.my_fun
utils.my_fun.log_separator1()

# 方式二:导入指定模块 from 包名 import 模块名 -->--->调用方式:模块名.功能名
from utils import my_fun
my_fun.log_separator1()

# 方式三:导入__init__模块里__all__变量包含模块 from 包名 import * -->--->调用方式:模块名.功能名
from utils import *
my_fun.log_separator1()

# 方式四:导入指定模块指定功能 from 包名.模块 import 功能名 -->--->调用方式:功能名
from utils.my_fun import log_separator1
log_separator1()

# 方式五:导入指定模块所有功能(模块变量__all__里包含功能) from 包名.模块 import * -->--->调用方式:功能名
from utils.my_fun import *
log_separator1()
log_separator3()

# 方式六:方式一加别名: import 包名.模块名 as 别名 -->调用方式:别名.功能名
import utils.my_fun as mf
mf.log_separator1()
mf.log_separator3()

# 方式七:方式二加别名: from 包名 import 模块名 as 别名 -->调用方式:别名.功能名
from utils import my_fun as mf
mf.log_separator1()
mf.log_separator3()

# 方式八:方式四加别名:from 包名.模块 import 功能名 as 别名 -->--->调用方式:别名
from utils.my_fun import log_separator1 as log1
log1()



# 2. 导入包两种路径
# 相对路径: 从当前文件所在目录开始查找
from utils.my_fun import log_separator1, log_separator3

# 绝对路径: 从项目的根目录下开始查找
from 第二章.utils.my_fun import log_separator1, log_separator3

log_separator1()
log_separator3()




