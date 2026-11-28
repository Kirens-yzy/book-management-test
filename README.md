# book-management-test
图书管理系统测试项目
> 包含功能测试、接口测试、接口自动化脚本

## 📌 项目简介
被测系统：Flask + MySQL 在线图书管理系统
独立完成整套测试流程：需求分析 → 编写测试用例 → 手工测试 → 接口调试 → 自动化回归 → 缺陷跟踪闭环

## 🛠️ 技术&工具栈
- 数据库：MySQL（造测试数据、数据库断言）
- 接口调试：Postman（接口关联、手工接口测试）
- 缺陷&用例管理：禅道（提交bug、管理测试用例）
- 自动化：Python + Requests + Pytest + Allure
- 辅助：JMeter（简单接口并发验证）

## 📁 目录说明
```
├── api_test/                # pytest 自动化脚本
│   ├── conftest.py          # fixture：获取 token、数据库连接、数据清理
│   ├── test_login.py        # 登录接口测试
│   ├── test_book.py         # 图书增删改查接口
│   └── test_borrow.py       # 借阅接口
├── testcase/                # 功能测试用例（markdown）
├── bugreport/               # bug 清单、禅道截图
├── postman_collection/      # Postman 导出接口集合
├── data/                    # yaml 测试数据，参数化读取
├── report/                  # Allure 测试报告
├── .gitignore
└── README.md
└── app.py                   # Flask后端被测服务
```
## ✨ 项目亮点
1. 使用Postman完成接口调试，提取token实现接口关联，覆盖正向、边界、异常入参场景
2. Pytest自动化框架：参数化、前置后置、接口关联，接入pymysql做数据库断言，校验落库一致性
3. Allure生成可视化测试报告
4. 使用禅道管理用例、提交缺陷，跟踪bug直到闭环
5. JMeter完成简单并发场景验证

## ▶️ 运行自动化脚本
```bash
pip install -r requirements.txt
pytest ./api_test/ --alluredir=report
allure serve report
```
