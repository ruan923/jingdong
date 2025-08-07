"""
页面对象模型(POM)包
包含所有的Page Object类，用于京东到家自动化脚本
"""

from .base_page import BasePage, BrowserManager
from .jd_store_page import JDStorePage
from .activity_center_page import ActivityCenterPage
from .coupon_page import CouponPage

__all__ = [
    'BasePage',
    'BrowserManager', 
    'JDStorePage',
    'ActivityCenterPage',
    'CouponPage'
]

__version__ = '1.0.0'
__author__ = 'Automation Team' 