a,b="he",12#定义变量a等于字符串he，变量b等于12，多变量之间用逗号隔开，等式右侧的值会依次赋给等式左侧的变量
print(a,b)
a,b=b,a#将变量a和b的值进行交换
print(a,b)
c,a,b=a,b,a
print(a,b,c)
a=b=c=10
print(a,b,c)
