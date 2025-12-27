'''
Dãy Fibonacci là dãy vô hạn các số tự nhiên bắt đầu bằng hai phần 0 và 1, các phần tử sau đó được
thiết lập theo quy tắc mỗi phần tử luôn bằng tổng hai phần tử trước nó
'''
def tao_day_f(n):
    if n == 1:
        f=[0]
    elif n == 2 :
            f=[0,1]
    else: 
        f=[0,1]
        for i in range (2,n):
            x=f[i-1] + f[i-2]
            f.append(x)
    return f
while True:
     n = int(input('nhap so luong phan tu: '))
     if n > 0:
         break
ket_qua = tao_day_f(n)
print(f'day fibonaci gom {n} so han la: ', ket_qua)
            