#!/usr/bin/env python3
import json
people=[]
while True:
    name = input("姓名:")
    if not name:
        break
    dept = input("部门:")
    people.append({"name":name,"department":dept})
print (people)
with open("mingdan.json","w",encoding="utf=8")as f:
    json.dump(people, f, ensure_ascii=False, indent=2)
with open("mingdan.json",encoding="utf-8")as f:
    data = json.load(f)
print("文件内容:",data)
counts={}
for p in data:
    dept = p["department"]
    if dept not in counts:
        counts[dept] = 0
    counts[dept]+=1
print ("按部门统计:")
for dept, n in counts.items():
    print (dept,n)
