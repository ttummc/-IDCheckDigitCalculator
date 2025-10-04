def calculate_check_digit(id_17):
    # 输入验证
    if len(id_17)!= 17 or not id_17.isdigit():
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