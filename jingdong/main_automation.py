"""
京东到家自动化脚本主入口 - POM版本
提供统一的菜单界面，用户可以选择不同的自动化功能
"""

import subprocess
import sys
import os


def show_menu():
    """显示主菜单"""
    print("=" * 50)
    print("    京东到家自动化脚本菜单 (POM版本)")
    print("=" * 50)
    print("1. 100亿补贴流量活动报名")
    print("2. 创建新客优惠券")
    print("3. 创建配送费减免优惠券")
    print("4. 批量创建配送费减免优惠券")
    print("0. 退出程序")
    print("=" * 50)


def run_script(script_name, args=None):
    """运行指定的脚本"""
    try:
        if args:
            # 对于需要参数的脚本，通过环境变量传递
            env = os.environ.copy()
            env.update(args)
            subprocess.run([sys.executable, script_name], env=env, check=True)
        else:
            subprocess.run([sys.executable, script_name], check=True)
    except subprocess.CalledProcessError as e:
        print(f"脚本执行失败: {e}")
    except FileNotFoundError:
        print(f"脚本文件不存在: {script_name}")
    except KeyboardInterrupt:
        print("\n脚本执行被用户中断")


def main():
    """主程序"""
    while True:
        show_menu()
        
        try:
            choice = input("请选择功能 (0-4): ").strip()
            
            if choice == "0":
                print("程序退出，再见！")
                break
            elif choice == "1":
                print("\n启动100亿补贴流量活动报名...")
                run_script("process_for_10_billion_yuan_subsidies_pom.py")
            elif choice == "2":
                print("\n启动新客优惠券创建...")
                run_script("process_for_new_customer_coupons_pom.py")
            elif choice == "3":
                print("\n启动配送费减免优惠券创建...")
                # 设置单个创建模式
                run_script("process_for_reducing_delivery_fees_pom.py", {"AUTO_CHOICE": "1"})
            elif choice == "4":
                print("\n启动批量配送费减免优惠券创建...")
                # 设置批量创建模式
                run_script("process_for_reducing_delivery_fees_pom.py", {"AUTO_CHOICE": "2"})
            else:
                print("无效选择，请重新输入！")
                
        except KeyboardInterrupt:
            print("\n\n程序被用户中断，退出...")
            break
        except Exception as e:
            print(f"发生错误: {e}")
        
        # 等待用户确认后继续
        input("\n按回车键继续...")


if __name__ == "__main__":
    main() 