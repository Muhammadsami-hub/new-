# n = 5
# for i in range(1,n+1):
#     for j in range(1,n-i+1):
#         print(" ",end="")
#     for j in  range(1,2*i):
#         print("*",end="")
#     print()
        
# for i in range(n-1,0,-1):
#     for j in range(1,n-i+1):
#         print(" ",end="")
#     for j in  range(1,2*i):
#         print("*",end="") 
#     print()


# i = 0


# while i <4:
#     print(i)
#     i +=1

# else:
#     print("no break\n")



# while i <4:
#     i +=1
#     print(i)
#     break

# else:
#     print("no break\n")

i = 0
while i < 10:
    i += 1

    if i % 2 == 0:
        continue
        # print()
    print(i)
    


mylist = []

mysecondlist = [10,34,23]

print(type(mysecondlist))

listdata = ["stda",34]
print(type(listdata))
print(len(mylist))


mylist = [['cat','dog'],['life']]

print(mylist[0][0])