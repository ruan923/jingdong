from pages.base_page import BasePage


class CouponPage(BasePage):
    """优惠券创建页面"""
    
    # 元素选择器
    CREATE_NEW_ACTIVITY_BUTTON = ".tabs-btn .dj-button-focusBack"
    SELECT_STORE_BUTTON_TEXT = "选择门店"
    STORE_CHECKBOX_SELECTOR = ".dj-checkbox-icon"
    CONFIRM_BUTTON_TEXT = "确定"
    ACTIVITY_NAME_PLACEHOLDER = "可输入数字、汉字、英文.不支持输入符号，表情等"
    NEW_CUSTOMER_RADIO_XPATH = '//*[@id="app"]/div[2]/div[2]/div[3]/div[3]/form/div[1]/div/div/div/label[2]/span[1]'
    DISCOUNT_AMOUNT_PLACEHOLDER = "优惠金额"
    THRESHOLD_AMOUNT_PLACEHOLDER = "门槛金额"
    CREATE_ACTIVITY_BUTTON = '.dj-button--primary:has-text("创建活动") .dj-button-content'
    
    def __init__(self, page):
        super().__init__(page)
    
    def click_create_new_activity(self) -> None:
        """点击创建新活动按钮"""
        self.click_element(self.CREATE_NEW_ACTIVITY_BUTTON)
        print("已点击创建新活动按钮")
    
    def select_store(self) -> None:
        """选择门店"""
        # 点击选择门店按钮
        self.click_button_by_role(self.SELECT_STORE_BUTTON_TEXT)
        print("已打开门店选择对话框")
        
        # 勾选广州城市（或第一个可用选项）
        self.click_element(self.STORE_CHECKBOX_SELECTOR)
        print("已选择门店")
        
        # 点击确定按钮
        self.click_button_by_role(self.CONFIRM_BUTTON_TEXT)
        print("已确认门店选择")
    
    def set_activity_name(self, name: str) -> None:
        """设置活动名称"""
        self.fill_placeholder(self.ACTIVITY_NAME_PLACEHOLDER, name)
        print(f"已设置活动名称: {name}")
    
    def select_new_customer_type(self) -> None:
        """选择商家新客类型"""
        self.click_element(self.NEW_CUSTOMER_RADIO_XPATH)
        print("已选择商家新客类型")
    
    def set_discount_amount(self, amount: str) -> None:
        """设置优惠金额"""
        self.fill_placeholder(self.DISCOUNT_AMOUNT_PLACEHOLDER, amount)
        print(f"已设置优惠金额: {amount}")
    
    def set_threshold_amount(self, amount: str) -> None:
        """设置门槛金额"""
        self.fill_placeholder(self.THRESHOLD_AMOUNT_PLACEHOLDER, amount)
        print(f"已设置门槛金额: {amount}")
    
    def create_activity(self) -> None:
        """点击创建活动按钮"""
        self.click_element(self.CREATE_ACTIVITY_BUTTON)
        print("已点击创建活动按钮")
    
    def create_new_customer_coupon(
        self, 
        activity_name: str = "减配送费", 
        discount_amount: str = "1", 
        threshold_amount: str = "2"
    ) -> None:
        """创建新客优惠券活动的完整流程"""
        self.click_create_new_activity()
        self.select_store()
        self.set_activity_name(activity_name)
        self.select_new_customer_type()
        self.set_discount_amount(discount_amount)
        self.set_threshold_amount(threshold_amount)
        self.create_activity()
        print(f"新客优惠券活动创建完成: {activity_name}")
    
    def create_delivery_fee_reduction_coupon(
        self,
        activity_name: str = "减配送费优惠券",
        discount_amount: str = "3",
        threshold_amount: str = "5"
    ) -> None:
        """创建配送费减免优惠券的完整流程"""
        self.create_new_customer_coupon(activity_name, discount_amount, threshold_amount) 