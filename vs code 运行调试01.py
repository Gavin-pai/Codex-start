# 第1题
name = input("请输入用户名：")
password = input("请输入密码：")
if name == "admin" and password == "123456":
    print("登录成功")
elif name == "admin" or password == "123456":
    print("密码错误")
else:
    print("用户名错误")

# 第2题
num = int(input("请输入今天的步数："))
if num < 3000:
    print("运动太少啦，记得多起身走动~")
elif num < 6000:
    print("运动不足，明天可以多走一会儿呀")
elif num < 8000:
    print("快达标啦，再努努力就够啦")
else:
    print("今天运动达标啦！坚持得真棒~")

# 第3题
num = int(input("请输入商品金额："))
if num >= 500:
    num -= 100
elif num >= 300:
    num -= 50
else:
    num = num
print(f"还需支付：{num}元")

# 第4题
sum = 0
for i in range(1,8):
    money = int(input("请输入今天的零花钱："))
    sum += money
print(f"一周零花钱总共：{sum}元")

# 第5题
num = 333
while num <= 666:
    if num % 2 == 0:
        print(f"{num}")
        num += 1
    else:
        num += 1
        continue

# 第6题
for i in range(1,10):
    for j in range(1,10):
        print(f"{j}*{i}={j*i}",end=" ")
    print()

# 第7题
for i in range(1,51):
    if i % 3 == 0 and i % 5 != 0:
        print(f"{i}")

# 第8题
target_num = 10
while True:
    num = float(input("请输入数字：")) //1
    if num == target_num:
        print("恭喜猜对啦")
        break
    elif num > target_num:
        print("你猜的数字太大了")
    else:
        print("你猜的数字太小了")