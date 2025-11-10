# Method - 1: iterations
m=10**6+1
a=1
b=2
s=2
for i in range(3,m):
    
    c=a+b
    if c>4*(10**6):
        break
    if c%2==0:
        s+=c
    a=b
    b=c
print(s)

# Method - 2: On Observation E_n=4*E_(n-1)+E_(n-2)
# Method - 3 : Matrix Expo