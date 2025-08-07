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
    page.get_by_text('自营销活动').nth(1).click()
    page.get_by_text('优惠券').click()
    # 点击创建新活动
    page.locator('.tabs-btn .dj-button-focusBack').click()
    #选择门店
    page.get_by_role("button", name="选择门店").click()
    #勾选广州城市
    page.locator('.dj-checkbox-icon').click()
    page.get_by_role("button", name="确定").click()
    page.get_by_placeholder('可输入数字、汉字、英文.不支持输入符号，表情等').fill('减配送费')
    # 点击商家新客
    page.locator('//*[@id="app"]/div[2]/div[2]/div[3]/div[3]/form/div[1]/div/div/div/label[2]/span[1]').click()
    page.get_by_placeholder('优惠金额').fill('1')
    page.get_by_placeholder('门槛金额').fill('2')
    # 点击创建活动
    page.locator('.dj-button--primary:has-text("创建活动") .dj-button-content').click()


    page.pause()