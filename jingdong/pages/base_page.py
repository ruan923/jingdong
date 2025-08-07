from playwright.sync_api import Page, Browser, BrowserContext
from typing import Optional
import time


class BasePage:
    """基础页面类，包含通用的页面操作方法"""
    
    def __init__(self, page: Page):
        self.page = page
        
    def navigate_to(self, url: str) -> None:
        """导航到指定URL"""
        self.page.goto(url)
        
    def get_title(self) -> str:
        """获取页面标题"""
        return self.page.title()
        
    def click_element(self, selector: str, timeout: int = 5000) -> None:
        """点击元素"""
        self.page.locator(selector).click(timeout=timeout)
        
    def click_text(self, text: str, timeout: int = 5000) -> None:
        """根据文本点击元素"""
        self.page.locator(f'text={text}').click(timeout=timeout)
        
    def click_button_by_role(self, name: str, timeout: int = 5000) -> None:
        """根据role和名称点击按钮"""
        self.page.get_by_role("button", name=name).click(timeout=timeout)
        
    def fill_input(self, selector: str, text: str, timeout: int = 5000) -> None:
        """填充输入框"""
        self.page.locator(selector).fill(text, timeout=timeout)
        
    def fill_placeholder(self, placeholder: str, text: str, timeout: int = 5000) -> None:
        """根据placeholder填充输入框"""
        self.page.get_by_placeholder(placeholder).fill(text, timeout=timeout)
        
    def wait_for_element(self, selector: str, timeout: int = 5000) -> None:
        """等待元素出现"""
        self.page.wait_for_selector(selector, timeout=timeout)
        
    def is_element_visible(self, selector: str) -> bool:
        """检查元素是否可见"""
        return self.page.locator(selector).is_visible()
        
    def get_text(self, selector: str) -> str:
        """获取元素文本"""
        return self.page.locator(selector).text_content()
        
    def pause(self) -> None:
        """暂停脚本执行，用于调试"""
        self.page.pause()
        
    def wait(self, seconds: float) -> None:
        """等待指定秒数"""
        time.sleep(seconds)


class BrowserManager:
    """浏览器管理器，负责创建和配置浏览器实例"""
    
    @staticmethod
    def get_browser_config():
        """获取浏览器配置"""
        return {
            "no_viewport": True,
            "user_data_dir": r"C:\Users\Karry\AppData\Local\Google\Chrome\User Data\Profile 1",
            "headless": False,
            "channel": "chrome",
            "args": [
                "--disable-blink-features=AutomationControlled",
                "--disable-web-security",
                "--disable-features=VizDisplayCompositor",
                "--start-maximized",
                "--disable-infobars",
                "--no-first-run",
            ]
        }
    
    @staticmethod
    def create_browser_context(playwright) -> BrowserContext:
        """创建浏览器上下文"""
        config = BrowserManager.get_browser_config()
        return playwright.chromium.launch_persistent_context(**config)
    
    @staticmethod
    def get_page(browser_context: BrowserContext) -> Page:
        """获取页面实例"""
        pages = browser_context.pages
        if pages:
            return pages[0]
        else:
            return browser_context.new_page() 