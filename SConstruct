import os
from SCons.Script import ARGUMENTS, Environment, Exit

# 使用 ARGUMENTS['board'] 直接获取
board = ARGUMENTS.get('board', None)

if not board:
    print("Error: Please specify the target board using --board=<board_name>")
    Exit(1)

print(f"Building for platform: {board}")

# 构建环境和平台配置
platform_dir = os.path.join("platform", board)

# 检查平台目录是否存在
if not os.path.isdir(platform_dir):
    print(f"Error: Platform directory '{platform_dir}' does not exist.")
    Exit(1)

env = Environment()

# 加载平台配置
platform_config = os.path.join(platform_dir, "platform_config.py")
if os.path.isfile(platform_config):
    exec(open(platform_config).read())
else:
    print(f"Warning: Platform config '{platform_config}' not found. Using default settings.")


# 假设默认目标是编译某个源代码文件
env.Program("firmware", ["src/main.cpp"])
