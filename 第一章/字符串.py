x="I said:'hello'"#字符串需要用引号括起，字符串内有引号时，外层引号和内层引号必须不同，否则会报错
print(x)
print('I said:"hello"')#字符串需要用引号括起，字符串内有引号时，外层引号和内层引号必须不同，否则会报错
print('''I said:'he said "hello"'.''')#使用三引号可以包含单引号和双引号
print("this \
is \
good")#斜杠\仅用于换行，不能用于换行后继续写代码，字符串过长时可以使用\进行换行
#part 2
s=1.75
print(s)
print("I am " + str(s) + " m tall")#正确的  >>I am 1.75 m tall，str()函数可以将数字转换为字符串
print("I am s m tall")#错误的  >>I am s m tall
#字符串中的s就是个字符，和前面的变量s没有关系！！！
#字符串必须用引号括起来，用引号括起来的就是字符串，变量不需要引号！！！
a=4
b=5
print("a+b")#错误的  >>a+b,不会打出9！！！
print(a+b)#正确的  >>9
#pert 3 三双引号字符串  三双引号字符串可以包含换行符、制表符以及其他特殊字符
para_str="""多行字符串可以使用制表符
TAB(\t)。
也可以使用换行符[\n]。
<html><head><title>
friends CGI demo</title></head>
<body><h3>error</h3>
<form><input type=button value=back
onclick="window.history.back()"></form>
</body></html>
"""#三双引号字符串
print(para_str)#输出三双引号字符串
#part 4 字符串的下标
a="ABCD"#有n个字符的字符串，从左往右数，下标从0到n-1；从右往左数，下标从-1到-n，编号就是下标
print(a[-1])#输出D
print(a[0])#输出A
print(a[2])#输出C
#part 5 字符串的拼接、重复和切片
a="ABCD"
b="1234"
c=a+b#字符串的拼接使用加号“+”进行
print(c)#输出ABCD1234
d=a*3#字符串的重复使用乘号“*”进行
print(d)#输出ABCDABCDABCD
e=a[0:3]#字符串的切片使用冒号“:”进行，左闭右开区间
print(e)#输出ABC
f=a+b[1]
print(f)#输出ABCD2
#字符串内的字符是不可更改的
#a="ABCD"
#a[0]="a"   错误的，字符串内的字符是不可更改的  
# >>Traceback (most recent call last):
#  File "c:\Users\Mr.CRN\Desktop\python\字符串.py", line 48, in <module>
#    a[0]="a"#错误的，字符串内的字符是不可更改的
#    ~^^^
#TypeError: 'str' object does not support item assignment
#part 6 用in not in判断字符串是否包含某个字符或子串
a="Helle"
b="world"
print("llo" in a)#>>True         in运算符用于判断字符串是否包含某个字符或子串，返回值为布尔值True或False
print("ord" not in b)#>>False    not in运算符用于判断字符串是否不包含某个字符或子串，返回值为布尔值True或False
print("loe" in a)#输出False