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



