print("这条路我走定了")
# ===== Day 1: Python 基础唤醒 =====

# --- 变量和类型 ---
name = "zwj"
age = 20
score = 88.5
print(f"我叫{name}，{age}岁，分数{score}")

# --- 列表 ---
tasks = ["学 Python", "学 FastAPI", "做项目"]
tasks.append("找实习")
tasks.remove("学 Python")
print(f"前两个任务：{tasks[:2]}")

# --- 字典 ---
student = {"name": "zwj", "age": 20, "major": "AI"}
student["skill"] = "Python"
print(f"{student['name']} 的专业是 {student['major']}")

# --- 循环 ---
for i, task in enumerate(tasks, 1):
    print(f"任务{i}：{task}")


# --- 函数 ---
def greet(name: str) -> str:
    return f"你好，{name}！今天开始卷。"


print(greet("zwj"))

# --- 文件读写 ---
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("AI 后端学习笔记\nDay 1 启动\n")

with open("test.txt", "r", encoding="utf-8") as f:
    print("文件内容：", f.read())

print("\n✅ Day 1 Python 基础唤醒完成")