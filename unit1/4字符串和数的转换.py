#int(x)  把字符串x转换为整数（x不会变成整数，int(x)这个表达式的值是整数）
#float(x)  把字符串x转换为小数
#str(x)  把x转换为字符串
#eval(x)  把字符串x当成有效的表达式来求值并返回计算结果
#程序出现错误多半是由于做了不合法的转换，如int(x)而x为"a12"或"12.34"  float(x)而x为"abc"
a=15
b="12"
c=a+b#错误的语句，因为a是整数，b是字符串，不能直接相加
print(a+int(b))#正确的语句，int(b)把b的值输出为整数，再与a相加，输出27
print(str(a)+b)#正确的语句，str(a)把a输出为字符串，再与b相加，输出"1512"
c=1+float("3.5")
print(c)#输出4.5
print(3+eval("4.5"))#输出7.5
print(eval("3+2"))#把字符串"3+2"当成有效的表达式来求值并返回计算结果，输出5
print(eval("3+a"))#输出18
#补充：int(x)也可用于将小数转换为整数，直接舍弃小数部分
int(3.9)#输出3
int(-3.9)#输出-3
#python数据类型
#int      整数       123456
#float    浮点数     3.1415926
#complex  复数       3+4j
#str      字符串     "Hello, World!"
#list     列表       [1,2,3.5,'a', 'b', 'c']
#tuple    元组       (1,2,3.5,'a', 'b', 'c')
#bool     布尔值     True or False
#dict     字典       {"alpha": 1, "b": 2}
#set      集合       {1, 2, 3,"a", "b", "c"}