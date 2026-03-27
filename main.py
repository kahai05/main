import os
import random
import time

# 模块 1：数据模型定义 (OOP 规范)
class Student:
    #学生数据类：负责存储和格式化单个学生的信息
    def __init__(self, serial, name, gender, class_num, student_id, college):
        # 初始化属性
        self.serial = serial
        self.name = name
        self.gender = gender
        self.class_num = class_num
        self.student_id = student_id
        self.college = college
    def __str__(self):
        # 魔术方法：当使用 print(student) 时，会自动调用此方法返回友好的字符串格式
        return f"【学生信息】学号:{self.student_id} | 姓名:{self.name} | 性别:{self.gender} | 班级:{self.class_num}班 | 学院:{self.college}"

# 模块 2：核心逻辑控制类 (OOP 规范)
class ExamSystem:
    #考场管理系统类：负责处理文件I/O、查找、随机点名与文件生成逻辑
    def __init__(self, file_path):
        self.file_path = file_path
        self.students_list = []  # 用于存储所有Student对象的列表，方便随机打乱
        self.students_dict = {}  # 用于存储 学号->Student对象的字典
        self.shuffled_students = []  # 缓存打乱后的考场座位顺序，保证准考证和安排表一致

    @staticmethod
    def validate_student_id(student_id: str) -> bool:
        """
        静态方法：对输入的学号进行基础校验。
        不需要实例化即可调用，仅作为工具函数验证学号是否全为数字且长度合理。
        """
        return student_id.isdigit() and len(student_id) == 7

    def load_data(self):
        """信息初始化：读取文本文件，实例化学生对象并存储"""
        try:  # 尝试执行文件读取操作，包裹可能抛出异常的代码块
            with open(self.file_path, 'r', encoding='utf-8') as f:  # 使用 with 上下文管理器安全打开文件，指定 utf-8 编码防止中文乱码
                lines = f.readlines()  # 一次性读取文件的所有行，按列表形式返回
                for line in lines[1:]:  # 跳过第一行的表头，从第二行开始遍历数据
                    parts = line.strip().split()  # 去除行首尾换行符和空格
                    if len(parts) >= 6:  # 数据校验：确保每行至少有6个字段，防止空行或残缺数据导致索引越界
                        # 将切片后的前6个元素分别赋值给对应的变量
                        serial, name, gender, class_num, stu_id, college = parts[:6]

                        # 实例化 Student 类，传入刚才解包提取到的数据
                        student = Student(serial, name, gender, class_num, stu_id, college)

                        self.students_list.append(student)  # 将实例化后的对象追加到系统的列表容器中
                        self.students_dict[stu_id] = student  # 同时将该对象存入字典，键为学号，值为对象本身，用于后续的极速查找

            print(f"成功加载 {len(self.students_list)} 名学生的数据。")  # 友好提示加载成功及数量

        except FileNotFoundError:  # 捕获文件丢失异常
            print(f"【系统严重异常】找不到文件 '{self.file_path}'，请确认该文件与本代码位于同一目录下！")  # 给出友好的错误定位提示

   def search_student(self):
        """功能1：查找学生信息"""
        stu_id = input("\n请输入要查询的学号：").strip()

        # 调用静态方法进行格式校验
        if not self.validate_student_id(stu_id):
            print("【提示】学号格式不合法，请输入7位纯数字学号。")
            return

        # 利用字典的高效查询
        student = self.students_dict.get(stu_id)
        if student:
            print(student)  # 这里会自动调用 Student 类里的 __str__ 方法
        else:
            print(f"【查无此人】系统中不存在学号为 '{stu_id}' 的学生。")

    def random_roll_call(self):
        """功能2：随机点名"""
        # [人工逐行审查注释开始]
        input_str = input("\n请输入需要随机点名的学生数量：").strip()  # 接收用户输入，并去除首尾空格

        try:  # 开启异常捕获，防范用户乱输入引发系统崩溃
            num = int(input_str)  # 尝试将用户输入的字符串强制转换为整数（核心风险点：非数字会引发 ValueError）

            total_students = len(self.students_list)  # 获取系统当前载入的学生总人数

            if num <= 0 or num > total_students:  # 逻辑校验：点名人数不能是负数、0，且不能超过总人数（硬性要求）
                print(f"【数量非法】输入数值超出有效范围，请输入 1 到 {total_students} 之间的整数。")  # 提示有效边界
                return  # 提前结束当前方法，防止后续代码执行

            # random.sample 是标准库函数，能从列表中无放回地随机抽取指定数量的元素，完美满足“不重复随机”的要求
            lucky_students = random.sample(self.students_list, num)

            print(f"--- 本次随机点名的 {num} 位同学是 ---")  # 打印分割线
            for idx, stu in enumerate(lucky_students, 1):  # 使用 enumerate 生成带序号的迭代，起始值为 1
                print(f"{idx}. {stu.name} (学号: {stu.student_id})")  # 格式化输出被点名学生的关键信息

        except ValueError:  # 专门捕获 int() 转换失败时抛出的非数值异常
            print("【输入格式错误】您输入的不是纯数字字符，点名失败！")

    def generate_exam_schedule(self):
        """功能3：生成考场安排表"""
        if not self.students_list:
            print("数据为空，无法生成考场安排表！")
            return

        # 浅拷贝一份列表用于打乱，避免破坏原始数据的顺序
        self.shuffled_students = self.students_list.copy()
        random.shuffle(self.shuffled_students)  # 就地随机打乱列表顺序

        # 获取当前时间并格式化
        current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        output_file = "考场安排表.txt"

        try:
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(f"生成时间：{current_time}\n")  # 写入首行时间要求
                f.write("-" * 30 + "\n")
                f.write("座位号\t姓名\t学号\n")

                for seat_num, student in enumerate(self.shuffled_students, start=1):
                    f.write(f"{seat_num}\t{student.name}\t{student.student_id}\n")
            print(f"\n【成功】考场安排表已生成：{os.path.abspath(output_file)}")
        except Exception as e:
            print(f"写入考场安排表时发生错误：{e}")

    def generate_admission_tickets(self):
        """功能4：生成准考证目录与文件"""
        if not self.shuffled_students:
            print("\n【逻辑冲突】请先执行功能[3]生成考场安排表，否则无法确定座位号！")
            return

        folder_name = "准考证"

        # 检查文件夹是否存在，不存在则创建
        if not os.path.exists(folder_name):
            os.makedirs(folder_name)

        try:
            for seat_num, student in enumerate(self.shuffled_students, start=1):
                # 格式化文件名，如：01.txt, 02.txt (使用 :02d 进行补零)
                filename = f"{seat_num:02d}.txt"
                file_path = os.path.join(folder_name, filename)  # 使用 os 拼接跨平台兼容的路径

                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(f"============ 准考证 ============\n")
                    f.write(f"考场座位号：{seat_num}\n")
                    f.write(f"考生姓名：{student.name}\n")
                    f.write(f"考生学号：{student.student_id}\n")
                    f.write(f"所属学院：{student.college}\n")
                    f.write(f"================================\n")

            print(f"\n【成功】已成功生成 {len(self.shuffled_students)} 份准考证，存放于 '{folder_name}' 文件夹中。")
        except Exception as e:
            print(f"写入准考证文件时发生错误：{e}")

    def run(self):
        """系统主运行循环"""
        print("====== 欢迎使用学生信息与考场管理系统 ======")
        self.load_data()

        if not self.students_list:
            return  # 加载失败直接退出

        while True:
            print("\n" + "=" * 40)
            print("1. 查找学生信息")
            print("2. 随机点名抽查")
            print("3. 生成全班考场安排表")
            print("4. 批量生成准考证文件")
            print("0. 退出系统")
            print("=" * 40)

            choice = input("请输入功能序号 (0-4)：").strip()

            if choice == '1':
                self.search_student()
            elif choice == '2':
                self.random_roll_call()
            elif choice == '3':
                self.generate_exam_schedule()
            elif choice == '4':
                self.generate_admission_tickets()
            elif choice == '0':
                print("感谢使用，系统已安全退出。")
                break
            else:
                print("无效指令，请输入 0 到 4 之间的数字。")


# 模块 3：程序入口
if __name__ == "__main__":
    # 实例化系统控制器，指定需要读取的源文件
    system = ExamSystem("人工智能编程语言学生名单.txt")
    # 启动系统的主事件循环
    system.run()