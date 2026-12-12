# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
from fractions import Fraction
def run(d):
    start=num(d["start"],1,1000000);end=num(d["end"],start,1000000)
    if end-start+1>10000:raise ValueError("frame limit")
    seen=set();workers=[]
    for x in rows(d["workers"],64):
        i=ident(x["id"]);r=num(x["rate_milli_fps"],1,1000000);cap=num(x["max_frames"],0,10000)
        if i in seen or type(x["available"]) is not bool:raise ValueError("invalid worker")
        seen.add(i)
        if x["available"] and cap:workers.append((i,r,cap))
    workers.sort();counts={i:0 for i,_,_ in workers}
    for _ in range(end-start+1):
        eligible=[(Fraction(counts[i]+1,r),i) for i,r,cap in workers if counts[i]<cap]
        if not eligible:break
        counts[min(eligible)[1]]+=1
    cursor=start;out=[]
    for i,r,_ in workers:
        n=counts[i]
        if n:out.append({"worker":i,"start":cursor,"end":cursor+n-1,"frames":n,"estimated_milliseconds":(n*1000000+r-1)//r});cursor+=n
    return {"assignments":out,"assigned_frames":cursor-start,"unassigned_frames":end-cursor+1,"estimated_makespan_ms":max((x["estimated_milliseconds"] for x in out),default=0)}
