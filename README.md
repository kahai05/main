\# 程锦轩-25361022-第二次人工智能编程作业



\## 1. 任务拆解与 AI 协作策略

\*   \*\*步骤 1：构建基础 OOP 框架与数据模型。\*\* 我首先让 AI 帮我定义了 `Student` 数据类（包含魔术方法 `\_\_str\_\_`）以及 `ExamSystem` 逻辑控制类的主体框架，确保代码从一开始就符合面向对象规范。

\*   \*\*步骤 2：实现安全的文件 I/O 与数据初始化。\*\* 接着，我要求 AI 编写 `load\_data` 方法。在此阶段，我特别强调了不能使用 `pandas` 等第三方库，并要求必须加入 `try-except` 捕获 `FileNotFoundError`，以保证系统的健壮性。同时引入了静态方法校验学号。

\*   \*\*步骤 3：实现核心业务逻辑（防呆设计）。\*\* 在开发“随机点名”功能时，我让 AI 重点处理异常交互。通过协作，我们完善了对非数字字符输入的拦截（捕获 `ValueError`），以及对点名人数越界的逻辑限制。

\*   \*\*步骤 4：生成复杂多层级文件与业务逻辑闭环。\*\* 最后一步，我让 AI 利用 `os`、`random`、`time` 标准库，实现考场表的乱序生成以及对应准考证文件的批量创建。我还主动审查并修复了“如果未生成考场表就直接生成准考证”的业务逻辑漏洞。





\## 2. 核心 Prompt 迭代记录

在生成系统核心框架时，我经历了一次典型的 Prompt 调优过程：



\*   \*\*初代 Prompt：\*\* “帮我写一个Python学生点名和排考场的系统，读取‘人工智能编程语言学生名单.txt’文件，可以随机抽取学生，还可以生成考场安排表和一堆准考证TXT文件。”

\*   \*\*AI 生成的问题/缺陷：\*\* AI 给出的第一版代码虽然能运行，但完全是“面向过程”的流水账代码（没有类和对象）。其次，它在读取文件时私自引入了 `import pandas as pd`（违反了作业仅限标准库的规定）。最后，没有做任何异常处理，输入错误直接红字报错崩溃。

\*   \*\*优化后的 Prompt (追问)：\*\* “你的代码不符合工程规范。请重构代码：1. 严格使用面向对象编程 (OOP)，定义 `Student` 数据类（包含 `\_\_init\_\_` 和 `\_\_str\_\_`）以及 `ExamSystem` 类。2. \*\*绝对禁止\*\*使用 pandas，只能使用 os, random, time 等 Python 标准库读取文件。3. 必须使用 try-except 代码块处理文件丢失异常 (FileNotFoundError) 和非法数值转换异常 (ValueError)。请重新输出完整代码。”





\## 3. Debug 与异常处理记录

在测试“随机点名”功能时，我发现了一个 AI 初始逻辑的漏洞，并进行了修复：



\*   \*\*漏洞现象：\*\* 当系统提示“请输入需要随机点名的学生数量：”时，如果我误输入了字母（比如输入了 "abc" 或者汉字 "五"），程序会直接崩溃并抛出 `ValueError: invalid literal for int() with base 10`。

\*   \*\*解决过程：\*\* 我首先通过阅读 Traceback 报错信息，定位到错误发生在 `num = int(input\_str)` 这一行。因为强制类型转换遇到了非数字字符。为了解决这个问题，我没有依赖 AI，而是自行在这一段逻辑外层包裹了 `try-except ValueError` 代码块。如果捕获到该异常，不再中断程序，而是执行 `print("【输入格式错误】您输入的不是纯数字字符，点名失败！")` 并 `return`，极大提升了用户体验和系统的稳定性。





\## 4. 人工代码审查 (Code Review)

&#x20;   def random\_roll\_call(self):

&#x20;       """功能2：随机点名"""

&#x20;       input\_str = input("\\n请输入需要随机点名的学生数量：").strip() 

&#x20;       

&#x20;       try:  

&#x20;           num = int(input\_str)  # 核心风险点：尝试将字符串转为整数，如果输入字母会抛出 ValueError

&#x20;           total\_students = len(self.students\_list)  

&#x20;           

&#x20;           # 逻辑校验：点名人数不能是负数、0，且不能超过总人数（防御性编程）

&#x20;           if num <= 0 or num > total\_students:  

&#x20;               print(f"【数量非法】请输入 1 到 {total\_students} 之间的整数。")  

&#x20;               return  # 提前结束方法，避免向 random.sample 传入非法数量

&#x20;               

&#x20;           # random.sample 能从列表中无放回地随机抽取指定数量的元素，满足“不重复”要求

&#x20;           lucky\_students = random.sample(self.students\_list, num) 

&#x20;           

&#x20;           print(f"--- 本次随机点名的 {num} 位同学是 ---")  

&#x20;           for idx, stu in enumerate(lucky\_students, 1):  # enumerate 生成带序号的迭代，指定起始索引为 1

&#x20;               print(f"{idx}. {stu.name} (学号: {stu.student\_id})") 

&#x20;               

&#x20;       except ValueError:  # 捕获非法输入造成的异常，保证系统不崩溃

&#x20;           print("【输入格式错误】您输入的不是纯数字字符，点名失败！")





