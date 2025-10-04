# 身份证校验码计算器 / ID Check Digit Calculator

一个用于计算中国身份证（18位）最后一位校验码的小程序。  
A small script that calculates the final (18th) check digit for a Chinese ID number from the first 17 digits.

---

## 功能简介 / Features
- 输入 17 位数字，输出对应的校验码（0-9 或大写 `X`）。  
- 输入校验（长度与数字验证），并返回友好的错误信息。  
- 采用国家标准的加权因子与映射表计算校验位。  
- Simple input validation (length and digit check).  
- Uses official weighting factors and mapping table to compute the check digit.

---

## 要求 / Requirements
- Python 3.x
- 无需额外第三方依赖（纯标准库实现）。

---

## 安装 / Installation
将脚本保存为 `calculate_check_digit.py`（或你喜欢的文件名）。  
Save the script as `calculate_check_digit.py` (or any preferred filename).

---

## 使用说明 / Usage

在终端运行脚本并按提示输入前 17 位数字：  
Run the script in a terminal and enter the first 17 digits when prompted:

```bash
python calculate_check_digit.py
# 或者（如果你的环境使用 python3 命令）
python3 calculate_check_digit.py
```

示例输入/输出 / Example:

```
请输入前17位身份证号：11010519491231002
校验码为：X
```

```
Enter the first 17 digits of the ID: 11010519491231002
Check digit: X
```

---

## 脚本说明 / Script explanation

核心函数 `calculate_check_digit(id_17)` 做了以下几件事：  
The core function `calculate_check_digit(id_17)` does the following:

1. 验证输入：长度必须为 17 且全部为数字。  
   Validate input: must be 17 characters and all digits.
2. 使用加权因子表对前 17 位逐位相乘并求和：  
   Multiply each digit by its weight and sum the results.
   加权因子（对应前 17 位）：`[7,9,10,5,8,4,2,1,6,3,7,9,10,5,8,4,2]`
3. 计算 `sum % 11` 得到余数，用余数在映射表中定位校验码：  
   Compute `sum % 11` and map the remainder to the check code.
   校验码映射表（余数 0..10 对应）：`['1','0','X','9','8','7','6','5','4','3','2']`

---

## 代码片段 / Code snippet

```python
def calculate_check_digit(id_17):
    # 输入验证
    if len(id_17) != 17 or not id_17.isdigit():
        return "错误：请输入17位纯数字"

    # 加权因子表（对应前17位权重）
    weights = [7,9,10,5,8,4,2,1,6,3,7,9,10,5,8,4,2]

    # 计算加权和
    total = sum(int(id_17[i]) * weights[i] for i in range(17))

    # 计算余数并映射校验码
    remainder = total % 11
    check_codes = ['1','0','X','9','8','7','6','5','4','3','2']

    return check_codes[remainder]

# 主程序
if __name__ == "__main__":
    id_input = input("请输入前17位身份证号：")
    result = calculate_check_digit(id_input)

    if len(result) == 1 and (result.isdigit() or result == 'X'):
        print(f"校验码为：{result}")
    else:
        print(result)
```

---

## 错误处理 / Error handling
- 如果输入不是 17 位数字，将返回错误提示（中文）。  
  If the input is not 17 digits, the function returns a Chinese error message.
- 你可以根据需要修改函数以返回异常或英文错误信息。  
  You can modify the function to raise exceptions or return English error messages as needed.

---

## 扩展建议 / Suggestions for extension
- 支持批量文件输入/输出（从文件读取多条 17 位并输出完整 18 位）。  
- 增加单元测试（`unittest` 或 `pytest`）来验证边界条件。  
- 将函数改为抛出异常并在 CLI 层捕获，以便更灵活地集成到其他程序中。  
- Add bulk file I/O (read many 17-digit entries and output full 18-digit IDs).  
- Add unit tests (`unittest` or `pytest`).  
- Make the function raise exceptions and handle them in the CLI for easier integration.

---

## 许可证 / License
你可以自由使用和修改此脚本。  
Feel free to use and modify this script.

---

## 联系 / Contact
如需帮助或想加入改进建议，请回复该 README 或在脚本中留下你的联系方式。  
If you need help or want to suggest improvements, reply in the conversation or add contact info in the script.
