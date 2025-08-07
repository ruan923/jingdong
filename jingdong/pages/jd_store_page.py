from pages.base_page import BasePage


class JDStorePage(BasePage):
    """京东到家商店页面"""
    
    # URL常量
    STORE_URL = "https://store.jddj.com/"
    
    # 元素选择器
    CONFIRM_BUTTON_TEXT = "确认"
    ACTIVITY_CENTER_TEXT = "活动中心"
    
    def __init__(self, page):
        super().__init__(page)
    
    def open_store(self) -> None:
        """打开京东到家商店页面"""
        self.navigate_to(self.STORE_URL)
        print(f"页面标题: {self.get_title()}")
    
    def confirm_login(self) -> None:
        """确认登录，处理可能出现的确认对话框"""
        try:
            # 尝试通过文本点击确认按钮
            self.click_text(self.CONFIRM_BUTTON_TEXT)
        except Exception:
            try:
                # 如果第一种方式失败，尝试通过role点击
                self.click_button_by_role(self.CONFIRM_BUTTON_TEXT)
            except Exception:
                # 如果都失败，说明可能不需要确认或页面结构变化
                print("未找到确认按钮，可能已自动登录")
    
    def go_to_activity_center(self) -> None:
        """导航到活动中心"""
        self.click_text(self.ACTIVITY_CENTER_TEXT)
        print("已导航到活动中心")
    
    def complete_initial_setup(self) -> None:
        """完成初始设置：打开页面、确认登录、进入活动中心"""
        self.open_store()
        self.confirm_login()
        self.go_to_activity_center() 