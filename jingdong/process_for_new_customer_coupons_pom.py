"""
京东到家新客优惠券自动化脚本 - POM版本
使用Page Object Model模式重构，提高代码的可维护性和可读性
"""

from playwright.sync_api import sync_playwright
from pages.base_page import BrowserManager
from pages.jd_store_page import JDStorePage
from pages.activity_center_page import ActivityCenterPage
from pages.coupon_page import CouponPage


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
        coupon_page = CouponPage(page)
        
        try:
            # 步骤1: 打开商店页面并完成初始设置
            print("=== 步骤1: 初始化设置 ===")
            store_page.complete_initial_setup()
            
            # 步骤2: 导航到优惠券创建页面
            print("\n=== 步骤2: 导航到优惠券页面 ===")
            activity_center.navigate_to_coupon_creation()
            
            # 步骤3: 创建新客优惠券活动
            print("\n=== 步骤3: 创建新客优惠券 ===")
            coupon_page.create_new_customer_coupon(
                activity_name="减配送费",
                discount_amount="1", 
                threshold_amount="2"
            )
            
            print("\n=== 脚本执行完成 ===")
            print("新客优惠券活动已成功创建")
            
            # 暂停以便查看结果
            page.pause()
            
        except Exception as e:
            print(f"脚本执行过程中发生错误: {e}")
            # 即使出错也暂停，便于调试
            page.pause()
        
        # 注意：不关闭浏览器，保持页面打开状态


if __name__ == "__main__":
    main() 