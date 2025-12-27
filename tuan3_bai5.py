'''
Viết chương trình in ra màn hình tam giác Pascal theo định dạng.

'''
from math import factorial
def tinh_c(k,n):# tinh giai thua !
    return int(factorial(n)/(factorial(k)*factorial(n-k)))
while True:
    n = int(input('nhap so dong cua tam giac pascal: '))
    if n > 0:
        break
for i in range (0,n+1):
    for j in range (0,i+1):
        print(tinh_c(j,i),end='\t')
    print('\n')