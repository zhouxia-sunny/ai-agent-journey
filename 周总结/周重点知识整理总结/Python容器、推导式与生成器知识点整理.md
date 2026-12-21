# Python 容器、推导式与生成器知识点整理

> 整理范围：容器（list / tuple / dict / set / str）、推导式（列表 / 字典 / 集合）、生成器（生成器表达式与生成器函数）
> 适用版本：Python 3.6+（部分新特性标注了最低版本要求）

---

## 一、容器（Container）

### 1.1 什么是容器

容器是能够存放多个元素的数据结构。Python 内置的常用容器有五种：

| 容器 | 归类 | 可变性 | 有序性 | 元素重复 | 字面量写法 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| list 列表 | 序列 | 可变 | 有序 | 可重复 | `[1, 2, 3]` |
| tuple 元组 | 序列 | 不可变 | 有序 | 可重复 | `(1, 2, 3)` |
| str 字符串 | 序列 | 不可变 | 有序 | 可重复（只能是字符） | `"abc"` |
| dict 字典 | 映射 | 可变 | 有序（3.7+ 保留插入顺序） | 键唯一 | `{"a": 1}` |
| set 集合 | 散列表 | 可变 | 无序 | 自动去重 | `{1, 2, 3}` |

补充说明：

- `frozenset` 是不可变集合，可以作为字典的键或集合的元素。
- **可哈希（hashable）** 是字典键和集合元素的门槛：不可变对象（数字、字符串、元组）一般可哈希；`list`、`dict`、`set` 本身不可哈希，不能当作键或集合元素。

### 1.2 列表 list 常用操作

```python
fruits = ["apple", "banana", "cherry"]

# 查
fruits[0]          # 'apple' 正向索引
fruits[-1]         # 'cherry' 反向索引
fruits[1:3]        # ['banana', 'cherry'] 切片（返回新列表）
"banana" in fruits # True

# 增
fruits.append("date")          # 追加单个元素
fruits.extend(["elder", "fig"])# 逐个追加多个元素
fruits.insert(0, "avocado")    # 在指定位置插入
fruits + ["grape"]             # 拼出新列表，原列表不变

# 改
fruits[0] = "apricot"          # 按索引赋值

# 删
fruits.pop()                   # 删除并返回末尾元素
fruits.remove("fig")           # 按值删除第一个匹配项，找不到报 ValueError
del fruits[0]                  # 按索引删除
fruits.clear()                 # 清空

# 其他
fruits.index("cherry")         # 返回首个匹配项的下标
fruits.count("apple")          # 统计出现次数
fruits.sort()                  # 原地排序，返回 None
fruits.reverse()               # 原地反转
```

#### append 与 extend 的区别（易错点）

| 特性 | `append(x)` | `extend(iterable)` |
| :--- | :--- | :--- |
| 追加方式 | 把 `x` 当作**一个整体元素**追加 | 把 `iterable` 中的**每个元素逐个**追加 |
| 参数要求 | 任意对象 | 必须是可迭代对象 |
| 结果示例 | `[1, 2].append([3, 4])` → `[1, 2, [3, 4]]` | `[1, 2].extend([3, 4])` → `[1, 2, 3, 4]` |
| 传入整数 | 合法 | `TypeError: 'int' object is not iterable` |

注意：字符串也是可迭代对象，`["a"].extend("bc")` 得到的是 `["a", "b", "c"]`，不是 `["a", "bc"]`。

#### sort 与 sorted 的区别

| 特性 | `list.sort()` | `sorted(iterable)` |
| :--- | :--- | :--- |
| 本质 | 列表的**方法** | 内置**函数** |
| 适用范围 | 只能是 `list` | 任意可迭代对象（元组、字符串、集合、字典键等） |
| 是否改原数据 | 原地修改 | 不改动原数据，返回新列表 |
| 返回值 | `None` | 新的已排序列表 |
| 内存开销 | 低（O(1) 额外空间） | 高（需复制一份 O(n)） |

两者共用的参数：

- `key`：提取比较键的函数，如 `key=len`、`key=lambda x: x["score"]`、`key=str.lower`。
- `reverse`：`True` 为降序，默认 `False` 升序。
- 二者均为**关键字参数**，`my_list.sort(True)` 会报错，必须写 `my_list.sort(reverse=True)`。
- 排序是**稳定的**（Timsort 算法），相等元素的原有相对顺序保持不变。

```python
words = ["banana", "pie", "apple", "kiwi"]
words.sort(key=len)                 # ['pie', 'kiwi', 'apple', 'banana']

students = [{"name": "Alice", "score": 88},
            {"name": "Bob", "score": 95}]
students.sort(key=lambda x: x["score"], reverse=True)  # Bob 在前

# 陷阱：sort 返回 None，不能赋值接收
result = words.sort()   # result 是 None
```

### 1.3 元组 tuple

不可变序列，常用于表示**固定结构的记录**，可哈希，能作为字典键。

```python
point = (3, 4)
x, y = point              # 解包
print(point[0])           # 索引访问正常

# 单元素元组必须加逗号
single = (1,)             # 若写成 (1) 则是整数 1

# 不可变：以下操作都不存在
# point[0] = 5            # TypeError
# point.append(6)         # AttributeError

# 元组没有 sort/extend 等方法，排序需借助 sorted
ordered = tuple(sorted(point))
```

### 1.4 字典 dict

键值映射，键必须可哈希且唯一。

```python
user = {"name": "yxy", "age": 18}

# 查
user["name"]              # 'yxy'，键不存在时抛 KeyError
user.get("gender", "未知")# 键不存在返回默认值，不抛异常

# 增 / 改
user["gender"] = "男"
user.update({"hobbies": ["reading"]})   # 批量更新
user.setdefault("city", "北京")         # 键存在则返回原值，不存在则写入默认值

# 删
user.pop("age")           # 删除并返回值
del user["gender"]
user.popitem()            # 删除并返回最后一个键值对（LIFO）

# 遍历
for k in user: ...                 # 遍历键
for k, v in user.items(): ...      # 遍历键值对
for v in user.values(): ...        # 遍历值

# 合并（3.9+）
a = {"x": 1}; b = {"y": 2}
merged = a | b            # {'x': 1, 'y': 2}，右侧覆盖左侧同名键
```

### 1.5 集合 set

元素唯一、无序，适合去重与集合运算。

```python
s1 = {1, 2, 3}
s2 = {3, 4}

# 去重
unique = set([1, 1, 2, 3])       # {1, 2, 3}

# 集合运算
s1 & s2        # {3}        交集
s1 | s2        # {1,2,3,4}  并集
s1 - s2        # {1, 2}     差集
s1 ^ s2        # {1,2,4}    对称差

# 方法形式
s1.intersection(s2)
s1.union(s2)
s1.issubset({1,2,3,4})   # True

# 增删
s1.add(4)
s1.discard(9)            # 不存在也不报错
s1.remove(1)             # 不存在会抛 KeyError

# 创建空集合只能用 set()，因为 {} 是空字典
empty = set()
```

### 1.6 容器如何选择

- 需要**按顺序访问、频繁增删** → `list`
- 需要**不可变、可哈希、当字典键** → `tuple`
- 需要**键值映射、快速查找** → `dict`
- 需要**去重、集合运算、成员判断** → `set`
- 需要**成员判断极快但只读** → `frozenset`

---

## 二、推导式（Comprehension）

推导式是“循环 + 条件判断”的语法糖，底层由 C 层优化实现，通常比等效的 `for` 循环更快（经验值约快 20%~50%，随场景变化）。它属于**立即求值**：一写出来就把整个容器算好放进内存。

### 2.1 列表推导式

语法：`[表达式 for 变量 in 可迭代对象 if 条件]`

```python
# 基本用法
squares = [x**2 for x in range(5)]              # [0, 1, 4, 9, 16]

# 条件过滤
even_squares = [x**2 for x in range(10) if x % 2 == 0]   # [0, 4, 16, 36, 64]

# 三元表达式做“条件赋值”
labels = ["even" if x % 2 == 0 else "odd" for x in range(5)]
# ['even', 'odd', 'even', 'odd', 'even']

# 嵌套循环（相当于双层 for）
pairs = [(x, y) for x in range(2) for y in range(2)]
# [(0, 0), (0, 1), (1, 0), (1, 1)]

# 多条件
nums = [x for x in range(20) if x % 2 == 0 if x % 3 == 0]  # 多个 if 相当于 and
```

### 2.2 字典推导式

语法：`{键表达式: 值表达式 for 变量 in 可迭代对象 if 条件}`，注意中间有冒号。

```python
square_dict = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# 键值反转
reversed_data = {v: k for k, v in {"a": 1, "b": 2}.items()}
# {1: 'a', 2: 'b'}

# 过滤字典
scores = {"Alice": 85, "Bob": 59, "Charlie": 92}
passed = {name: score for name, score in scores.items() if score >= 60}
# {'Alice': 85, 'Charlie': 92}
```

### 2.3 集合推导式

语法：`{表达式 for 变量 in 可迭代对象 if 条件}`，与字典推导式的区别是**没有冒号**。

```python
unique_squares = {x**2 for x in [-2, -1, 0, 1, 2]}   # {0, 1, 4}

chars = {c for c in "abracadabra" if c not in "abc"}  # {'d', 'r'}
```

### 2.4 “元组推导式”的误区

Python **没有**元组推导式。写圆括号得到的是**生成器对象**，不是元组：

```python
gen = (x**2 for x in range(5))       # <generator object ...>
tup = tuple(x**2 for x in range(5))  # (0, 1, 4, 9, 16) 转成元组要显式调用 tuple()
```

### 2.5 性能与可读性

- **推荐用推导式**：逻辑简单（单层循环 + 简单条件），代码更紧凑、意图更清晰。
- **不要强用推导式**：多层嵌套、条件复杂、一行写不完时，可读性会急剧下降，应退回普通 `for` 循环。
- 推导式会**立即**占满内存，数据量极大时应改用生成器表达式。

---

## 三、生成器（Generator）

生成器采用**惰性求值（Lazy Evaluation）**：定义时不做任何计算，只有在被迭代、被 `next()` 请求时，才逐个产生数据并立即释放。

### 3.1 生成器表达式

语法与列表推导式一致，只是把方括号换成圆括号。

```python
# 列表推导式：立即算好全部，占用 O(n) 内存
squares_list = [x**2 for x in range(10)]

# 生成器表达式：只记录生成规则，初始内存 O(1)
squares_gen = (x**2 for x in range(10))
```

**技巧**：生成器表达式作为函数的**唯一参数**时，外层圆括号可以省略：

```python
total = sum(x * x for x in range(1_000_000))   # 无需写成 sum((...))
has_even = any(x % 2 == 0 for x in range(100))
max_val = max(x * 2 for x in range(100))
```

### 3.2 生成器函数（yield）

函数体内只要出现 `yield`，调用它就得到一个生成器对象，而不是直接执行函数体。

```python
def count_up(n):
    i = 0
    while i < n:
        yield i          # 每次 yield 暂停，交出值；下次 next 从暂停处继续
        i += 1

gen = count_up(3)
next(gen)   # 0
next(gen)   # 1
next(gen)   # 2
next(gen)   # StopIteration

# yield from：把子生成器/可迭代对象的元素逐个转发出去（3.3+）
def chain(*iterables):
    for it in iterables:
        yield from it

list(chain([1, 2], "ab"))   # [1, 2, 'a', 'b']
```

生成器表达式可视为生成器函数的简化写法，两者产出的都是**生成器对象**。

### 3.3 内存对比实测

```python
import sys, time

N = 10_000_000

# 列表推导式：立即求值
list_comp = [x**2 for x in range(N)]
mem_list = sys.getsizeof(list_comp)      # 约 80 MB 量级

# 生成器表达式：惰性求值
gen_expr = (x**2 for x in range(N))
mem_gen = sys.getsizeof(gen_expr)        # 约 0.1 KB 量级（固定开销）

print(f"列表: {mem_list/1024/1024:.2f} MB, 生成器: {mem_gen/1024:.2f} KB")

# 再看初始化耗时：列表要算完所有值，生成器几乎瞬间返回
start = time.time()
gen_expr = (x**2 for x in range(N))
print(f"生成器初始化: {time.time() - start:.6f} 秒")

print(next(gen_expr))   # 真正计算发生在取值时
print(next(gen_expr))
```

要点：生成器无论数据规模多大，初始内存都近似常数级；列表推导式则随 N 线性增长。

### 3.4 生成器只能遍历一次

生成器是“消耗品”，遍历结束后即耗尽，再次遍历为空。需要重复使用就必须重新创建或转成列表/元组。

```python
gen = (x for x in range(3))
print(list(gen))   # [0, 1, 2]
print(list(gen))   # []   <- 已耗尽
```

同时，生成器不是序列，**不支持索引和切片**：`gen[0]`、`gen[1:3]` 均不可用；调试时也看不到内容，需临时 `list(gen)` 查看。

### 3.5 生成器的其他能力

| 方法 | 用途 |
| :--- | :--- |
| `next(g)` | 取下一个值，耗尽抛 `StopIteration` |
| `g.send(value)` | 向暂停在 `yield` 处的生成器送入值，并取下一个产出（可做协程式用法） |
| `g.close()` | 关闭生成器，在暂停处抛 `GeneratorExit` |
| `g.throw(etype)` | 在暂停处引发指定异常 |
| `g.gi_yieldfrom` | 返回当前委托的 `yield from` 子生成器（3.3+） |

补充：生成器、迭代器与可迭代对象的关系——可迭代对象实现 `__iter__`；迭代器还实现 `__next__`；生成器是一种现成的迭代器。

---

## 四、三者核心对比

| 对比项 | 容器（以 list 为例） | 推导式 `[...]` | 生成器表达式 `(...)` |
| :--- | :--- | :--- | :--- |
| 产出类型 | `list`/`dict`/`set` 等 | `list`/`dict`/`set` | `generator` |
| 求值时机 | 随代码逐步构建 | 定义时立即算完 | 按需惰性求值 |
| 内存占用 | O(n) | O(n) | O(1) 固定开销 |
| 能否重复遍历 | 能 | 能 | 只能一次 |
| 能否索引 / 切片 | 能（集合除外） | 能 | 不能 |
| 典型场景 | 需要随机访问、多次复用 | 小数据量、结构转换 | 大数据量、流式处理、聚合计算 |

---

## 五、常见陷阱与最佳实践

1. **`my_list.sort()` 返回 `None`**：不要写 `result = my_list.sort()`；需要新列表用 `sorted()`。
2. **`extend()` 传入非可迭代对象报错**：`nums.extend(3)` 抛 `TypeError`，传入单个元素用 `append()`。
3. **元组推导式不存在**：`(...)` 得到的是生成器，转元组要 `tuple(...)`。
4. **单元素元组要加逗号**：`(1,)` 才是元组，`(1)` 是整数。
5. **空集合只能 `set()`**：`{}` 创建的是空字典。
6. **字典键必须可哈希**：`list`、`dict`、`set` 不能当键；元组可以。
7. **集合无序**：不要依赖 `set` 的输出顺序。
8. **推导式里的循环变量会泄漏**（Python 2 会泄漏，Python 3 已隔离到独立作用域，但闭包延迟绑定仍需注意）。
9. **生成器里的延迟绑定陷阱**：

   ```python
   gens = [ (lambda: i) for i in range(3) ]   # 注意闭包捕获
   # 生成器表达式同理，循环变量在执行时才取值，不是定义时
   ```

10. **大数据量优先生成器**：只要不需要随机访问和多次复用，数百万级数据应使用生成器表达式，避免一次性占用大量内存甚至内存溢出。
11. **管道式处理**：多级生成器串联可以形成数据处理流水线，且可随时中断，后续数据不会被计算。

   ```python
   data = range(100)
   odd = (x for x in data if x % 2 != 0)
   squared = (x**2 for x in odd)
   for val in squared:
       if val > 100:
           break
       print(val)
   ```
