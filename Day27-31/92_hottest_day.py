weather = (("Monday", 28), ("Tuesday", 31), ("Wednesday", 29), ("Thursday", 34), ("Friday", 30))
hottest_day = weather[0]
for day in weather:
    if day[1] > hottest_day[1]:
        hottest_day = day
print(hottest_day[0], hottest_day[1])
