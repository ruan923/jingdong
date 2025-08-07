from pages.base_page import BasePage


class ActivityCenterPage(BasePage):
    """活动中心页面"""
    
    # 元素选择器
    TRAFFIC_ACTIVITY_TEXT = "流量活动"
    SELF_MARKETING_ACTIVITY_TEXT = "自营销活动"
    COUPON_TEXT = "优惠券"
    SIGNUP_BUTTON_XPATH = '//*[@id="app"]/div/div[3]/div/div/div[3]/div[2]/button/div[2]'
    IMMEDIATE_SIGNUP_TEXT = "立即报名"
    CHECKBOX_SELECTOR = ".el-checkbox__inner"
    
    def __init__(self, page):
        super().__init__(page)
    
    def go_to_traffic_activity(self) -> None:
        """进入流量活动页面"""
        # 点击第二个流量活动元素（nth(1)表示索引为1）
        self.page.get_by_text(self.TRAFFIC_ACTIVITY_TEXT).nth(1).click()
        print("已进入流量活动页面")
    
    def go_to_self_marketing_activity(self) -> None:
        """进入自营销活动页面"""
        # 点击第二个自营销活动元素（nth(1)表示索引为1）
        self.page.get_by_text(self.SELF_MARKETING_ACTIVITY_TEXT).nth(1).click()
        print("已进入自营销活动页面")
    
    def go_to_coupon_section(self) -> None:
        """进入优惠券板块"""
        self.click_text(self.COUPON_TEXT)
        print("已进入优惠券板块")
    
    def click_signup_button(self) -> None:
        """点击报名按钮（流量活动专用）"""
        self.click_element(self.SIGNUP_BUTTON_XPATH)
        print("已点击报名按钮")
    
    def click_immediate_signup(self) -> None:
        """点击立即报名按钮"""
        self.click_text(self.IMMEDIATE_SIGNUP_TEXT)
        print("已点击立即报名")
    
    def check_agreement_checkbox(self) -> None:
        """勾选协议复选框"""
        self.click_element(self.CHECKBOX_SELECTOR)
        print("已勾选协议复选框")
    
    def complete_traffic_activity_signup(self) -> None:
        """完成流量活动报名流程"""
        self.go_to_traffic_activity()
        self.click_signup_button()
        self.click_immediate_signup()
        self.check_agreement_checkbox()
        print("流量活动报名流程已完成")
    
    def navigate_to_coupon_creation(self) -> None:
        """导航到优惠券创建页面"""
        self.go_to_self_marketing_activity()
        self.go_to_coupon_section()
        print("已导航到优惠券创建页面") 