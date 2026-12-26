s=input("请输入两个整数，用逗号分隔：")
numbers=s.split(",")#把输入的字符串按逗号分隔成两个子串，返回一个列表
print(int(numbers[0])+int(numbers[1]))#把列表中的两个子串转换为整数后相加，并输出结果