score =85
if score>=90:
    print("优秀")
elif score>=80:
    print("良好")
elif score>=60:
    print("及格")
else:
    print("不及格")

print("---------------------------------")
total=0
for i in range(1,101):
    if i<=10:
        print(f"1~10的所有数字如下：{i}")

    number=i
    if number%2==0 and i<=10:
        print(f"1~10所有偶数如下:{number}")

    total += i
    if i==100:
        print(f"1~100的总和如下:{total}")

print("---------------------------------")

count=10
while count>0:
    count-=1
print(f"倒计时结束")


# ==============================
# 练习1：成绩判断
# ==============================

score = 85

if score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 60:
    print("及格")
else:
    print("不及格")


print("---------------------------------")


# ==============================
# 练习2：for循环
# ==============================

# 输出1~10的所有数字
for i in range(1, 11):
    print(i)

# 输出1~10的所有偶数
for i in range(1, 11):
    if i % 2 == 0:
        print(i)

# 计算1~100的总和
total = 0

for i in range(1, 101):
    total += i

print(f"1~100的总和：{total}")


print("---------------------------------")


# ==============================
# 练习3：while循环
# ==============================

count = 10

while count > 0:
    print(count)
    count -= 1

print("倒计时结束")
