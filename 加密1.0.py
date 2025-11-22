import ctypes
import sys
import math
import logging
import os
import time
from datetime import datetime

# 检查并请求管理员权限
def require_admin():
    try:
        # 检查是否已经是管理员
        if ctypes.windll.shell32.IsUserAnAdmin():
            return True
            
        # 重新以管理员权限运行程序
        params = " ".join([f'"{arg}"' for arg in sys.argv])
        result = ctypes.windll.shell32.ShellExecuteW(
            None, "runas", sys.executable, params, None, 1
        )
        
        if result <= 32:
            # ShellExecute失败
            error_codes = {
                0: "系统内存或资源不足",
                2: "文件未找到",
                3: "路径未找到",
                5: "拒绝访问",
                8: "内存不足",
                11: "无效的格式",
                26: "共享冲突",
                27: "文件名过长",
                28: "失败",
                31: "没有关联的应用程序",
            }
            error_msg = error_codes.get(result, f"未知错误 (代码: {result})")
            print(f"请求管理员权限失败: {error_msg}")
            return False
            
        # 请求成功，当前实例应该退出
        print("正在以管理员权限重新启动程序...")
        time.sleep(2)  # 给新进程一些启动时间
        return False
        
    except Exception as e:
        print(f"请求管理员权限时发生错误: {e}")
        return False

# 配置日志系统
def setup_logging():
    # 定义日志目录路径
    log_dir = r"C:\bug\hj"
    
    # 创建目录（如果不存在）
    try:
        os.makedirs(log_dir, exist_ok=True)
        print(f"日志目录: {log_dir}")
    except OSError as e:
        print(f"创建日志目录失败: {e}")
        return None
    
    # 生成日志文件名（使用当前日期时间）
    log_filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".log"
    log_path = os.path.join(log_dir, log_filename)
    
    # 创建logger
    logger = logging.getLogger()
    logger.setLevel(logging.ERROR)  # 只记录ERROR和CRITICAL级别的日志
    
    # 清除任何现有的处理器
    logger.handlers.clear()
    
    # 创建文件handler并设置级别为ERROR
    try:
        file_handler = logging.FileHandler(log_path, encoding='utf-8')
    except PermissionError:
        print("没有权限在C盘创建日志文件")
        return None
        
    file_handler.setLevel(logging.ERROR)
    
    # 创建formatter
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    
    # 将formatter添加到handler
    file_handler.setFormatter(formatter)
    
    # 将handler添加到logger
    logger.addHandler(file_handler)
    
    return logger

# 数字转二进制函数
def number_to_binary(n):
    # 将数字转换为5位二进制（因为26的二进制是11010，需要5位）
    return bin(int(n))[2:].zfill(5)

# 主程序逻辑
def main():
    # 设置日志记录器
    logger = setup_logging()
    
    try:
        # 算法列表
        sf = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", 
              "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
              "21", "22", "23", "24", "25", "26"]
        
        sz = ""
        print("欢迎使用01密语")
        bl = input("输入英语,不要带标点符号: ").lower()  # 要求输入并转换为小写
        
        for i in bl:  # 单个的输出
            if i == "a":
                sz += number_to_binary(sf[0])
            elif i == "b":
                sz += number_to_binary(sf[1])
            elif i == "c":
                sz += number_to_binary(sf[2])
            elif i == "d":
                sz += number_to_binary(sf[3])
            elif i == "e":
                sz += number_to_binary(sf[4])
            elif i == "f":
                sz += number_to_binary(sf[5])
            elif i == "g":
                sz += number_to_binary(sf[6])
            elif i == "h":
                sz += number_to_binary(sf[7])
            elif i == "i":
                sz += number_to_binary(sf[8])
            elif i == "j":
                sz += number_to_binary(sf[9])
            elif i == "k":
                sz += number_to_binary(sf[10])
            elif i == "l":
                sz += number_to_binary(sf[11])
            elif i == "m":
                sz += number_to_binary(sf[12])
            elif i == "n":
                sz += number_to_binary(sf[13])
            elif i == "o":
                sz += number_to_binary(sf[14])
            elif i == "p":
                sz += number_to_binary(sf[15])
            elif i == "q":
                sz += number_to_binary(sf[16])
            elif i == "r":
                sz += number_to_binary(sf[17])
            elif i == "s":
                sz += number_to_binary(sf[18])
            elif i == "t":
                sz += number_to_binary(sf[19])
            elif i == "u":
                sz += number_to_binary(sf[20])
            elif i == "v":
                sz += number_to_binary(sf[21])
            elif i == "w":
                sz += number_to_binary(sf[22])
            elif i == "x":
                sz += number_to_binary(sf[23])
            elif i == "y":
                sz += number_to_binary(sf[24])
            elif i == "z":
                sz += number_to_binary(sf[25])
        
        print(sz)
        print("请尽快复制，程序将在十秒内退出。")
        time.sleep(10)
            
    except Exception as e:
        error_msg = f"致命错误: {str(e)}"
        print(error_msg)
        print("请到C:\\bug\\hj查看日志并发送给开发者")
        
        # 记录错误到日志
        if logger:
            logger.critical(error_msg, exc_info=True)
        else:
            print("日志系统初始化失败，无法记录错误详情")
        
        # 等待用户按键后再退出
        input("按回车键退出...")

# 程序入口点
if __name__ == "__main__":
    # 请求管理员权限
    if require_admin():
        # 如果已经是管理员或成功获取权限，运行主程序
        main()
    else:
        # 如果请求了管理员权限，当前实例应该退出
        # 添加一个暂停，让用户能看到信息
        print("程序即将退出...")
        time.sleep(2)