'''
hoc built - in functions 
map : cu phap map(function, sequence[,sequnce,...]
filter cu phap filter ( function,sequence ) => list luu y funtionc filter chi tra ve true . false
reduce cu phap reduce(function,sequence) => value luu y khi su dung reduce goi thu vien functools import reduce
 Viết hàm nhập lần lượt các phần tử của list (nhấn 1 để tiếp tục - nhấn bất kì để dừng
Sử dụng: 
-map để tạo ra list mới gồm các phần tử có giá trị gấp 2 lần các phần tử trong list cũ
-filter để lọc ra các số nguyên tố trong list cũ.
-reduce để tính tích các phần tử trong list

'''

from functools import reduce
# map : ten_function = list(map( lambda thamso1: expression, sequeces))

or_list = [-9,10,-11,11,21,7,13,9,56,2,18]
lst_double = list(map (lambda x: x*2, or_list))
print('list cũ gồm các phần tử', or_list)
print('list mới gồm các phần tử có giá trị gấp 2 lần',lst_double)

# filter : ten_functions = list(filter( function,sequeces ))

def check_prime(so):
    if so < 2 :
        return False
    elif so == 2:
        return True
    else:
        for i in range (2,so):
            if so%i==0:
                return False
        else:
             return True

lst_prime = list(filter( check_prime,or_list))
print('filter để lọc ra các số nguyên tố trong list cũ', lst_prime)

# reduce : tenfunction = reduce(fuction,sequence) = > tra ve value
tich=reduce(lambda x,y:x*y,or_list)
print('reduce để tính tích các phần tử trong list', tich)