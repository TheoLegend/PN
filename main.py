#no=int(input("enter no"))
#origno=no
#revno=0
#while no>0:
    #digit=no%10
    #revno=revno*10+digit
    #no//=10

#if origno==revno:
   #print("pallindrome no")
#else:
   #print("not pallindrom")

numberlargets=int(input("enter the lagest no"))

numbersmallest=int (input("enter the smallest number"))

while numbersmallest:
    numberstore=numbersmallest
    numbersmallest=numberlargets% numbersmallest
    numberlargets=numberstore

print("hcf :",numberlargets)    