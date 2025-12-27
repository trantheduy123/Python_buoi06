'''
Sử dụng lambda tính chu vi và diện tích của hình chữ nhât;

'''
cv_hcn = lambda dai, rong:( dai + rong ) *2
dientich_hcn = lambda dai, rong : dai *rong 
a,b = eval(input('nhap 2 so de tinh chu vi va dien tich hinh chu nhat: '))
print(f'{a}x{b} = {dientich_hcn(a,b)} dien tich hcn ')
print(f'( {a} + {b} ) x 2 = {cv_hcn(a,b)} chu vi hcn')