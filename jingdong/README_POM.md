# 京东到家自动化脚本 - POM版本使用说明

## 项目概述

本项目使用Page Object Model (POM) 设计模式重构了京东到家商家后台的自动化脚本，提高了代码的可维护性、可读性和可复用性。

## 目录结构

```
jingdong/
├── pages/                                    # Page Object 类目录
│   ├── __init__.py                          # 包初始化文件
│   ├── base_page.py                         # 基础页面类和浏览器管理器
│   ├── jd_store_page.py                     # 京东到家商店页面
│   ├── activity_center_page.py              # 活动中心页面
│   └── coupon_page.py                       # 优惠券页面
├── main_automation.py                       # 主入口脚本（推荐使用）
├── process_for_10_billion_yuan_subsidies_pom.py    # 100亿补贴活动脚本
├── process_for_new_customer_coupons_pom.py         # 新客优惠券脚本
├── process_for_reducing_delivery_fees_pom.py       # 配送费减免脚本
└── README_POM.md                           # 本说明文档
```

## 功能特性

### 1. 模块化设计
- **BasePage**: 提供通用的页面操作方法
- **BrowserManager**: 统一管理浏览器配置和创建
- **专用Page类**: 每个页面都有对应的Page Object类

### 2. 支持的功能
1. **100亿补贴流量活动报名**
2. **创建新客优惠券**
3. **创建配送费减免优惠券**
4. **批量创建多种配送费减免优惠券**

### 3. 错误处理
- 完善的异常处理机制
- 自动重试和容错处理
- 调试友好的暂停功能

## 使用方法

### 方法一：使用主菜单（推荐）

```bash
python main_automation.py
```

运行后会显示菜单，选择对应功能即可：
```
==================================================
    京东到家自动化脚本菜单 (POM版本)
==================================================
1. 100亿补贴流量活动报名
2. 创建新客优惠券
3. 创建配送费减免优惠券
4. 批量创建配送费减免优惠券
0. 退出程序
==================================================
```

### 方法二：直接运行单个脚本

```bash
# 100亿补贴活动报名
python process_for_10_billion_yuan_subsidies_pom.py

# 新客优惠券创建
python process_for_new_customer_coupons_pom.py

# 配送费减免优惠券创建
python process_for_reducing_delivery_fees_pom.py
```

## 环境要求

### 依赖包
```bash
pip install playwright
```

### 浏览器配置
脚本使用Chrome浏览器的特定用户配置文件，路径配置在 `base_page.py` 中：
```python
user_data_dir = r"C:\Users\Karry\AppData\Local\Google\Chrome\User Data\Profile 1"
```

如需修改，请编辑 `pages/base_page.py` 文件中的 `BrowserManager.get_browser_config()` 方法。

## POM设计模式优势

### 1. 代码复用
- 通用操作封装在BasePage中
- 页面特定操作封装在对应的Page类中
- 减少代码重复

### 2. 易于维护
- 页面元素变化时，只需修改对应的Page类
- 业务逻辑与页面操作分离
- 便于单元测试

### 3. 可读性强
- 代码结构清晰，业务逻辑一目了然
- 方法命名语义化，容易理解

### 4. 扩展性好
- 新增页面只需创建新的Page类
- 新增功能可复用现有的Page类

## 自定义配置

### 修改浏览器配置
编辑 `pages/base_page.py` 中的 `BrowserManager.get_browser_config()` 方法：

```python
@staticmethod
def get_browser_config():
    return {
        "user_data_dir": r"你的Chrome用户数据路径",
        "headless": False,  # True为无头模式
        # 其他配置...
    }
```

### 修改优惠券参数
编辑 `pages/coupon_page.py` 中的方法参数，或在调用时传入自定义参数：

```python
coupon_page.create_new_customer_coupon(
    activity_name="自定义活动名称",
    discount_amount="5",
    threshold_amount="10"
)
```

## 故障排除

### 常见问题

1. **浏览器无法启动**
   - 检查Chrome用户数据路径是否正确
   - 确保Chrome浏览器已安装

2. **元素定位失败**
   - 页面结构可能发生变化
   - 检查对应Page类中的选择器是否需要更新

3. **脚本中断**
   - 网络问题或页面加载慢
   - 脚本会自动暂停，可手动继续操作

### 调试建议

1. 使用 `page.pause()` 方法暂停脚本进行调试
2. 检查浏览器控制台的错误信息
3. 逐步执行每个操作方法进行问题定位

## 版本对比

| 功能 | 原版本 | POM版本 |
|------|--------|---------|
| 代码结构 | 线性脚本 | 模块化设计 |
| 可维护性 | 低 | 高 |
| 代码复用 | 无 | 高 |
| 扩展性 | 差 | 好 |
| 调试便利性 | 一般 | 好 |

## 贡献指南

1. 新增页面操作时，请创建对应的Page类
2. 遵循现有的命名规范和代码结构
3. 添加适当的注释和错误处理
4. 测试新功能的稳定性

## 许可证

本项目仅供学习和内部使用，请遵守相关网站的使用条款。 