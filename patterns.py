for i in range(1,11):
    print("Multiplication table of",i)
    for j in range(1,11):
        print(i,"X",j,"=",i*j)
start=int(input('Enter the starting range :'))
end=int(input('Enter the ending range :'))
print(f'Prime number between{start} and {end} is:')
for i in range(start,end+1):
    if i>1:
        for j in range(2,i):
            if i%j==0:
                break 
        else:
            print(i,end=" ") 
print() 
