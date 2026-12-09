import calendar as c
import time as t
import datetime as d
now=d.datetime.now()
today=d.date.today()
time=t.localtime()

print("(a) Current Date and time: ", now)
print("b) Current Year          :", today.year)                 # or local_time.tm_year
print("c) Month of the year     :", today.month)                # or local_time.tm_mon
print("d) Week number of year   :", today.isocalendar()[1])     # ISO week number (1-53)
print("e) Weekday of the week   :", today.isoweekday())            # Monday is 0, Sunday is 6
print("f) Day of year           :", time.tm_yday)         # 1 to 366
print("g) Day of the month      :", today.day)                  # or local_time.tm_mday
print("h) Day of week           :", today.isoweekday())
