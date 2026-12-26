#列表可以有0到任意多个元素，元素可以通过下标访问。列表由中括号[]括起来，元素之间用逗号分隔。
empty_list=[]#空列表
list1=['Google','Runoob',1997,2000]#列表元素可以是不同类型
list2=[1,2,3,4,5]#列表
print(empty_list)#输出空列表
print(list1)#输出列表
print("list1[0]:",list1[0])#输出列表第一个元素
list1[2]=2001#修改列表元素
print("修改后的列表list1:",list1)#输出修改后的列表
a=2
print("更新后的第三个元素为:",list1[a])#输出更新后的第三个元素
#用in判断列表是否包含某个元素，返回True或False
print("Runoob" in list1)#输出True
print("Runoob" not in list1)#输出False
print("Python" in list1)#输出False
print("Python" not in list1,"Google" in list1)#输出True True
#列表的切片操作
list3=['Google','Runoob',1997,2000]
print("list3[1:3]:",list3[1:3])#输出列表的第二个到第三个元素
print("list3[0:4]:",list3[0:4])#输出列表的所有元素
#列表的嵌套
list4=['Google','Runoob',1997,2000]
print("list4:",list4)
print("list4[0]:",list4[0])
#列表的内置函数和方法
list5=[1,2,3,4,5]
print("list5:",list5)
print("list5的长度:",len(list5))
print("list5的最大值:",max(list5))
print("list5的最小值:",min(list5))
#字符串分割成列表
#若x是字符串，则x.split()的值是一个列表，包含字符串x经空格、制表符、换行符分割后的所有子串
print("34\t\t45\n7".split())#输出['34', '45', '7']
#\t表示制表符，\n表示换行符
print("ab cd hello".split())#输出['ab', 'cd', 'hello']
s="12 34"
lst=s.split()#把字符串s按空格分隔成两个子串，返回一个列表
print(lst)#输出['12', '34']
#例题
print(input().split()[2][1])
#输入abc def 1234 567
#输出2
#解释：打印输入的字符串按空格分隔后的第三个子串的第二个字符