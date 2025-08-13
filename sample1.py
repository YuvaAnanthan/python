a=[11,45,8,23,14,12,78,45,89]

for i in a:
    i.splice[0:4]
    print("slice list",i)

for j in i:
    j.reverse(i)
    print("the reverse list:",j)

print("list has been successfull reversed")
