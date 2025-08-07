"""
京东到家配送费减免优惠券自动化脚本 - POM版本
使用Page Object Model模式，专门用于创建配送费减免类型的优惠券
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
            
            # 步骤3: 创建配送费减免优惠券活动
            print("\n=== 步骤3: 创建配送费减免优惠券 ===")
            coupon_page.create_delivery_fee_reduction_coupon(
                activity_name="配送费减免优惠券",
                discount_amount="3",  # 减免3元配送费
                threshold_amount="5"  # 满5元可用
            )
            
            print("\n=== 脚本执行完成 ===")
            print("配送费减免优惠券活动已成功创建")
            
            # 暂停以便查看结果
            page.pause()
            
        except Exception as e:
            print(f"脚本执行过程中发生错误: {e}")
            # 即使出错也暂停，便于调试
            page.pause()
        
        # 注意：不关闭浏览器，保持页面打开状态


def create_multiple_delivery_coupons():
    """创建多个不同金额的配送费减免优惠券"""
    coupon_configs = [
        {"name": "配送费减免1元", "discount": "1", "threshold": "5"},
        {"name": "配送费减免2元", "discount": "2", "threshold": "10"},
        {"name": "配送费减免3元", "discount": "3", "threshold": "15"},
        {"name": "配送费减免5元", "discount": "5", "threshold": "20"}
    ]
    
    with sync_playwright() as p:
        browser_context = BrowserManager.create_browser_context(p)
        page = BrowserManager.get_page(browser_context)
        
        store_page = JDStorePage(page)
        activity_center = ActivityCenterPage(page)
        coupon_page = CouponPage(page)
        
        try:
            # 初始化设置
            print("=== 批量创建配送费减免优惠券 ===")
            store_page.complete_initial_setup()
            activity_center.navigate_to_coupon_creation()
            
            # 循环创建多个优惠券
            for i, config in enumerate(coupon_configs, 1):
                print(f"\n=== 创建第{i}个优惠券: {config['name']} ===")
                coupon_page.create_delivery_fee_reduction_coupon(
                    activity_name=config['name'],
                    discount_amount=config['discount'],
                    threshold_amount=config['threshold']
                )
                
                # 如果不是最后一个，需要重新导航到创建页面
                if i < len(coupon_configs):
                    print("准备创建下一个优惠券...")
                    activity_center.navigate_to_coupon_creation()
            
            print(f"\n=== 批量创建完成，共创建{len(coupon_configs)}个优惠券 ===")
            page.pause()
            
        except Exception as e:
            print(f"批量创建过程中发生错误: {e}")
            page.pause()


if __name__ == "__main__":
    import os
    
    # 检查是否有自动选择参数（从主菜单调用）
    auto_choice = os.environ.get("AUTO_CHOICE")
    
    if auto_choice:
        choice = auto_choice
    else:
        # 可以选择运行单个创建或批量创建
        choice = input("选择运行模式：\n1. 创建单个配送费减免优惠券\n2. 批量创建多个配送费减免优惠券\n请输入选择 (1 或 2): ")
    
    if choice == "2":
        create_multiple_delivery_coupons()
    else:
        main() 