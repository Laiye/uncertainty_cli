# 不确定度分析工具 (Uncertainty Analysis Tool)

基于 uncertainties 库开发的专业不确定度分析CLI工具，支持数学模型设置、标准不确定度分析、不确定度分量计算、合成标准不确定度和扩展不确定度计算。

## 功能特点

- ✅ **数学模型设置**：支持任意复杂的数学表达式
- ✅ **标准不确定度分析**：为每个变量设置值和不确定度
- ✅ **不确定度分量计算**：基于灵敏度系数计算各分量
- ✅ **合成标准不确定度**：采用平方和根方法计算
- ✅ **扩展不确定度**：支持不同的包含因子（默认k=2）
- ✅ **CLI界面美化**：彩色输出，友好的用户体验
- ✅ **配置持久化**：自动保存和加载配置

## 安装依赖

```bash
pip install uncertainties colorama click
```

## 项目结构

```
uncertainty_cli/
├── main.py                      # 主程序入口
├── modules/
│   ├── __init__.py
│   ├── model.py                 # 数学模型管理器
│   ├── uncertainty.py           # 不确定度计算器
│   └── cli_utils.py             # CLI界面美化工具
├── uncertainty_config.json      # 配置文件（自动生成）
└── README.md                    # 项目说明文档
```

## 使用方法

### 基本命令

```bash
# 显示帮助信息
python main.py --help

# 显示版本信息
python main.py --version
```

### 示例1：基本数学运算

```bash
# 1. 设置数学模型：z = a * b + c
python main.py set-model --model "a * b + c"

# 2. 添加变量及其不确定度
python main.py add-variable --variable a --value 10 --uncertainty 0.5
python main.py add-variable --variable b --value 20 --uncertainty 0.3
python main.py add-variable --variable c --value 5 --uncertainty 0.2

# 3. 查看当前配置
python main.py show

# 4. 进行不确定度分析
python main.py analyze

# 5. 清除所有配置
python main.py clear
```

### 示例2：三角函数模型

```bash
# 设置三角函数模型：z = sin(x) * cos(y)
python main.py set-model --model "sin(x) * cos(y)"

# 添加变量（弧度值）
python main.py add-variable --variable x --value 0.785 --uncertainty 0.01
python main.py add-variable --variable y --value 1.57 --uncertainty 0.02

# 分析结果
python main.py analyze
```

### 示例3：复杂表达式

```bash
# 设置复杂模型：z = sqrt(a^2 + b^2)
python main.py set-model --model "sqrt(a ** 2 + b ** 2)"

# 添加变量
python main.py add-variable --variable a --value 3 --uncertainty 0.1
python main.py add-variable --variable b --value 4 --uncertainty 0.2

# 分析结果
python main.py analyze
```

## 支持的数学函数

### 基本运算符
- 加法：`+`
- 减法：`-`
- 乘法：`*`
- 除法：`/`
- 幂运算：`**`

### 三角函数
- 正弦：`sin(x)`
- 余弦：`cos(x)`
- 正切：`tan(x)`

### 指数和对数
- 指数函数：`exp(x)`
- 自然对数：`log(x)`

### 其他函数
- 平方根：`sqrt(x)`
- 绝对值：`abs(x)`

### 常量
- π（圆周率）：`pi`
- e（自然对数的底）：`e`

## 输出示例

```
============
| 不确定度分析结果 |
============

数学模型: a * b + c
变量信息:
  a = 10.0 ± 0.5
  b = 20.0 ± 0.3
  c = 5.0 ± 0.2

不确定度分量:
  a: 10.0000
  b: 3.0000
  c: 0.2000

合成标准不确定度: 10.4422
扩展不确定度 (95.45% 置信区间): 20.8844

最终结果: 205.0000 ± 20.8844 (95.45% 置信区间)
```

## 技术说明

### 不确定度计算原理

1. **不确定度分量**：使用灵敏度系数法计算各变量对结果的影响
2. **合成标准不确定度**：采用平方和根公式：  
   \( u_c = \sqrt{\sum (u_i)^2} \)
3. **扩展不确定度**：\( U = k \times u_c \)，其中k为包含因子

### 配置文件

程序会自动创建和管理 `uncertainty_config.json` 文件，保存模型和变量配置。

```json
{
  "model": "a * b + c",
  "variables": {
    "a": [10.0, 0.5],
    "b": [20.0, 0.3],
    "c": [5.0, 0.2]
  }
}
```

## 安全说明

- 程序使用安全的命名空间评估数学表达式，防止代码注入
- 变量名必须符合Python标识符规范（以字母或下划线开头）
- 所有输入都会进行类型检查和范围验证

## 常见问题

### Q: 为什么模型表达式验证失败？
A: 请检查表达式的语法是否正确，确保使用了支持的函数和运算符。

### Q: 如何处理三角函数？
A: 三角函数的参数应为弧度值，程序会自动处理不确定度的传播。

### Q: 配置文件在哪里？
A: 配置文件 `uncertainty_config.json` 会自动创建在程序运行目录。

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

---

**作者**：AI Assistant  
**版本**：1.0.0  
**日期**：2026-04-07