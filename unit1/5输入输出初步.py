#输出语句print
x="alpha"
y="beta"
z="gamma"
print(x,y,z)#连续输出多项，中间用空格隔开，然后换行
print(1,2,3,end="")#连续输出多项，中间用空格隔开，不换行。连续两个"表示空字符串
print("ok")#输出1 2 3ok 
#输入语句input
#格式  x=inout(y)  y是提示信息，x是输入的内容，输入的内容默认是字符串类型  >>输出y，等待用户输入，用户输入的内容赋值给x
name=input("请输入您的姓名：")
print("您好，",name,"！")
#实例，加法计算
a=input("请输入第一个数字：")
b=input("请输入第二个数字：")
c=int(a)+int(b)
print("两数之和为：",c)