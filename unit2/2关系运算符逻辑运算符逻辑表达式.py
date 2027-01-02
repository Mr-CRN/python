#关系运算符和bool类型
#六种关系运算符用于数值的比较
#== 等于
#!= 不等于
#> 大于
#< 小于
#>= 大于等于
#<= 小于等于
#比较的结果是bool类型，成立为True，不成立为False
print(3<5)#输出True
print(4!=7)#输出True
a=4
print(2<a<6<8)#输出True
print(2<a==4<6)#输出True
print(2<a>5)#输出False
b=a<6
print(b)#输出True
print(b==1)#输出True  True在python里等价于1，False等价于0
print(b==2)#输出False
b=a>6
print(b==0)#输出True  False在python里等价于0
a=True
print(a)#输出True
print(a==1)#输出True
print(a==0)#输出False
#关系运算符也能比较字符串（按字典序，大小写相关）
a="k"
print(a=="k")#输出True
a="abc"
print(a=="abc")#输出True
print(a=="ABC")#输出False
print("abc"<"abd")#输出True
print("abc"<"abcd")#输出True
print("abc"<"ABC")#输出False  小写字母的ASCII码大于大写字母的ASCII码
#逻辑运算符用于表达式的逻辑操作，有and、or、not三种，操作的结果时True或False
#与运算符 and
#exp1 and exp2  当且仅当exp1和exp2都为True（或相当于True）时，结果为True，否则为False
n=4
print(n>4 and n<5)#输出False
print(n>=2 and n<5 and n%2==0)#输出True
print(5 and False)#输出False  5相当于True，False相当于False，True and False= False
print(4 and True)#输出True  4相当于True，True相当于True，True and True= True
#0、""、[]、()、{}、None相当于False，其他都相当于True
#True可以看作1，False可以看作0
#或运算符 or
#exp1 or exp2  当且仅当exp1和exp2都为False（或相当于False）时，结果为False，否则为True
n=4
print(n>4 or n<5)#输出True
print(n<=2 or n>5)#输出False
#非运算符 not
#not exp  当exp为True（或相当于True）时，结果为False
#         当exp为False（或相当于False）时，结果为True
print(not 4<5)#输出False
print(not 5)#输出False  5相当于True，not True= False
print(not 0)#输出True  0相当于False，not False= True
print(not "abc")#输出False  "abc"相当于True，not True= False
print(not "")#输出True  ""相当于False，not False= True
print(not 4<5 and 4>6)#输出False  4<5为True，not True= False，4>6为False，False and False= False
print(not [])#输出True  []相当于False，not False= True
print(not [1,2,3])#输出False  [1,2,3]相当于True，not True= False
#逻辑运算符的优先级
#not > and > or
print(3<4 or 4>5 and 1>2)#输出True  4>5为False，1>2为False，False and False= False，3<4为True，True or False= True
print((3<4 or 4>5) and 1>2)#输出False  3<4为True，4>5为False，True or False= True，1>2为False，True and False= False
#not 4<5 and 4>6 即(not 4<5) and (4>6)
#逻辑表达式是短路计算的，即对逻辑表达式的计算，在整个表达式的值已经能够断定时就会停止
#各种运算符的优先级
#从高到低
#算数运算符 + - * / // % **
#关系运算符 == != > < >= <=
#逻辑运算符 not and or