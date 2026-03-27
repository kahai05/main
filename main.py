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

