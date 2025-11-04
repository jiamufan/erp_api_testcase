# ERP接口自动化测试项目

## 项目简介
基于Python的ERP系统接口自动化测试框架，支持订单OMS、仓配WDC、库存IMS、财务FIN四大核心模块的自动化测试。

## 功能特性
- ✅ 模块化设计，各业务模块独立测试
- ✅ 支持测试、预发、生产多环境
- ✅ MongoDB数据库操作支持
- ✅ Allure美观测试报告
- ✅ 完整的测试用例覆盖
- ✅ 并行测试执行
- ✅ 失败重试机制

## 项目结构
erp_api_autotest/
├── config/ # 配置管理
├── utils/ # 工具类
├── core/ # 核心基础类
├── api/ # API接口封装
├── tests/ # 测试用例
│ ├── oms/ # 订单管理测试
│ ├── wdc/ # 仓配管理测试
│ ├── ims/ # 库存管理测试
│ └── fin/ # 财务管理测试
├── reports/ # 测试报告
└── data/ # 测试数据


## 环境要求
- Python 3.8+
- MongoDB 4.4+
- Allure 2.13+

## 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt