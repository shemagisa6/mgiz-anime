# slot.py N : when the Nth Short after 15/01 goes to YouTube and becomes public
import sys,datetime as d
n=int(sys.argv[1]); day=d.date(2027,1,16)+d.timedelta((n-1)//3); k=(n-1)%3
u=[d.datetime.combine(day,d.time(17,15)),d.datetime.combine(day,d.time(22,15)),d.datetime.combine(day+d.timedelta(1),d.time(0,15))][k]
e=d.datetime(2027,1,1,10,5) if n==1 else d.datetime(2027,1,2,10,10)+d.timedelta(days=(n-2)//10,minutes=5*((n-2)%10))
print(f"{n}: publishAt {u:%Y-%m-%dT%H:%M:00Z}  scheduledAt {e:%Y-%m-%dT%H:%M:00Z}  | log: {day} {['12:15','17:15','19:15'][k]} \"le {e:%d/%m} à {e:%H:%M}\"")
