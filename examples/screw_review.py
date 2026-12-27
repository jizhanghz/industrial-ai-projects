# 第 01 期的分数分布，键是每 0.01 一档的编号，值是图片数
ok = {0:121, 1:26, 2:8, 3:10, 4:5, 5:2, 6:4, 7:1, 8:1, 10:2,
      11:4, 13:2, 14:1, 15:1, 21:1, 25:1, 26:1, 27:1, 30:1,
      36:1, 37:2, 48:1, 62:1, 65:1, 90:1}
ng = {5:1, 7:1, 10:1, 13:1, 46:2, 55:1, 60:1, 68:1, 71:1, 74:2,
      78:1, 82:1, 84:1, 89:2, 91:2, 92:1, 94:2, 95:1, 96:4,
      97:5, 98:11, 99:157}

def candidates(budget, max_miss=1, max_false=1):
    for low in range(100):
        miss = sum(n for k, n in ng.items() if k < low)
        for high in range(low + 1, 101):
            false = sum(n for k, n in ok.items() if k >= high)
            hold = sum(ok.get(k, 0) + ng.get(k, 0) for k in range(low, high))
            if hold <= budget and miss <= max_miss and false <= max_false:
                yield low / 100, high / 100, hold, miss, false

for budget in (20, 29, 30):
    print(budget, list(candidates(budget)))
