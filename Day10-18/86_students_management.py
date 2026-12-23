s1=int(input("enter first subject marks:"))
s2=int(input("enter second subject marks:"))
s3=int(input("enter third subject marks:"))
s4=int(input("enter four subject marks:"))
s5=int(input("enter five subject marks:"))
sum=(s1+s2+s3+s4+s5)
ave=sum/5
print("total marks:",sum)
print("average marks:",ave)
percentage=(sum/500)*100
print("percentage:",percentage)
if ave>=90:
    print("grade:A")
elif ave>=80:
    print("grade:B")
elif ave>=70:
    print("grade:c")
elif ave>=60:
    print("grade:d")
elif ave>=50:
    print("grade:e")
elif ave>=35:
    print("just pass")
else:
    print("fail")
