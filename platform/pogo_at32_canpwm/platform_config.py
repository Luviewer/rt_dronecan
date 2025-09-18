# platform/pogo_at32/platform_config.py

# 定义编译器的宏
env.Append(CPPFLAGS=['-DPOGO_AT32'])

# 添加平台特定的头文件路径
env.Append(CPPPATH=['platform/pogo_at32/include'])

# 如果有特定的库路径，也可以添加
env.Append(LIBPATH=['platform/pogo_at32/libs'])
