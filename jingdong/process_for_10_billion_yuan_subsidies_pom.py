"""
京东到家100亿补贴流量活动自动化脚本 - POM版本
使用Page Object Model模式重构，用于参与流量活动报名
"""

from playwright.sync_api import sync_playwright
from pages.base_page import BrowserManager
from pages.jd_store_page import JDStorePage
from pages.activity_center_page import ActivityCenterPage


def main():
    """主程序入口"""
    with sync_playwright() as p:
        # 创建浏览器上下文
        browser_context = BrowserManager.create_browser_context(p)
        
        # 获取页面实例
        page = BrowserManager.get_page(browser_context)
        
        # 初始化页面对象
        store_page = JDStorePage(page)
        activity_center = ActivityCenterPage(page)
        
        try:
            # 步骤1: 打开商店页面并完成初始设置
            print("=== 步骤1: 初始化设置 ===")
            store_page.complete_initial_setup()
            
            # 步骤2: 完成流量活动报名流程
            print("\n=== 步骤2: 流量活动报名 ===")
            activity_center.complete_traffic_activity_signup()
            
            print("\n=== 脚本执行完成 ===")
            print("100亿补贴流量活动报名已完成")
            
            # 暂停以便查看结果
            page.pause()
            
        except Exception as e:
            print(f"脚本执行过程中发生错误: {e}")
            # 即使出错也暂停，便于调试
            page.pause()
        
        # 注意：不关闭浏览器，保持页面打开状态


if __name__ == "__main__":
    main() 