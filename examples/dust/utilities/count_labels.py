

s = '00110010010111011001111' #假设这是你要处理的字符串
result = []
count = 0
for c in s:
    if c == '1':
        count += 1
    else:
        if count > 0:
            result.append(count)
        count = 0
if count > 0 :
    result.append(count)
print(len(result)) # 输出结果列表中元素的个数