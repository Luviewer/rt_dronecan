import os
from SCons.Script import ARGUMENTS, Environment, Exit

# 获取 --board 参数的值
board = ARGUMENTS.get('board', None)

# 如果没有指定 --board 参数，给出提示
if not board:
    print("Error: Please specify the target board using --board=<board_name>")
    Exit(1)

# 构建平台路径
platform_dir = os.path.join("platform", board)

# 检查平台目录是否存在
if not os.path.isdir(platform_dir):
    print(f"Error: Platform directory '{platform_dir}' does not exist.")
    Exit(1)

# 输出选定的平台
print(f"Building for platform: {board}")

# 创建 SCons 环境
env = Environment()

# 读取平台相关配置
platform_config = os.path.join(platform_dir, "platform_config.py")
if os.path.isfile(platform_config):
    exec(open(platform_config).read())  # 执行该平台的配置脚本
else:
    print(f"Warning: Platform config '{platform_config}' not found. Using default settings.")

# 假设默认目标是编译某个源代码文件
env.Program("firmware", ["src/main.cpp"])
