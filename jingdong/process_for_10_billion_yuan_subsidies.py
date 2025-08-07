import re

from playwright.sync_api import sync_playwright



"""
使用指定的Chrome profile打开京东到家网站
"""
# Chrome profile路径
chrome_profile_path = r"C:\Users\Karry\AppData\Local\Google\Chrome\User Data\Profile 1"

# 目标网址
target_url = "https://store.jddj.com/"

with sync_playwright() as p:
    # browser = p.chromium.launch(headless=False)
    browser = p.chromium.launch_persistent_context(
        no_viewport=True,
        user_data_dir=chrome_profile_path,
        headless=False,  # 显示浏览器窗口
        channel="chrome",  # 使用系统安装的Chrome
        args=[
            "--disable-blink-features=AutomationControlled",  # 避免被检测为自动化
            "--disable-web-security",  # 禁用web安全检查
            "--disable-features=VizDisplayCompositor",  # 提高兼容性
            "--start-maximized",  # 启动时最大化窗口
            "--disable-infobars",  # 禁用信息栏
            "--no-first-run",  # 跳过首次运行向导
        ]
    )
    # page = browser.new_page()
    pages = browser.pages
    if pages:
        page = pages[0]  # 使用已存在的页面
    else:
        page = browser.new_page()  # 如果没有页面则创建新页面
    page.goto("https://store.jddj.com/")
    print(page.title())
    try:
        page.locator('text=确认').click()
    except:
        page.get_by_role("button", name="确认").click()
    page.locator('text=活动中心').click()
    page.get_by_text('流量活动').nth(1).click()
    # 点击报名
    page.locator('//*[@id="app"]/div/div[3]/div/div/div[3]/div[2]/button/div[2]').click()
    page.get_by_text('立即报名').click()
    page.locator('.el-checkbox__inner').click()












    page.pause()
    # browser.close()



