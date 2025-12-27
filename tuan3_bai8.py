'''
   Khởi tạo thông tin của các gói cước di dộng : goi_cuoc={'D3':[15000,3,3],'DT30':[30000,7,7],'M50':[50000,1.2,30]}
-     Cho phép người dùng chọn các chức năng tương ứng từ danh mục :
·       Người dùng chọn chức năng 1: xem các gói cước (mã gói, giá, dung lượng, thời hạn) đang được lưu
trữ trên hệ thống (in dữ liệu thành các cột).
·       Người dùng chọn chức năng 2: thêm gói cước mới vào hệ thống (mỗi gói có một mã duy nhất không
được trùng nhau).
·       Người dùng chọn chức năng 3: cập nhật lại thông tin gói cước thông qua mã gói (thông báo không
cập nhật được nếu mã gói không tồn tại), nhấn 1 để quyết định thông tin nào cần cập nhật.
·       Người dùng chọn chức năng 4: tính dung lượng/ngày của các gói cước;
·       Nếu người dùng chọn các chức năng khác 4 chức năng trên thì thông báo tác vụ sai và thoát khỏi chương trình.
'''
def xem_goi_cuoc(du_lieu):
    print('{:10}{:10}{:10}{:10}'.format('mã gói', 'giá', 'dung lượng', 'thời hạn'))
    for k,v in du_lieu.items():
         print(' {:10}{:10}{:10}{:10}'.format(k, str(v[0]),str(v[1]),str(v[2])))
def them_goi_cuoc(du_lieu):
    ma_goi=input('nhap ma goi cuoc:')
    if ma_goi in du_lieu:
         print('ma goi cuoc da ton tai, vui long chon chuc nang cap nhat')
    else:
        gia=int(input('nhap gia goi cuoc'))
        dung_luong= int(input('nhap dung luong goi cuoc'))
        thoi_han= int(input('nhap thoi han'))
        du_lieu[ma_goi]=[gia,dung_luong,thoi_han]
        print('them moi thanh cong')

def cap_nhat_goi_cuoc(du_lieu):
    ma_goi= input('Nhap ma goi muon cap nhat :')
    if ma_goi in du_lieu:
        # luu du lieu cu
        gia=du_lieu[ma_goi][0]
        dung_luong=du_lieu[ma_goi][1]
        thoi_han=du_lieu[ma_goi][2]
        # luu chon cap nhat thong tin 
        lc_cn_gia=input('Nhan y de dong y cap nhat gia: ')
        if lc_cn_gia == 'y':
            gia=int(input('nhap gia moi cua goi cuoc: '))
        lc_cn_dl=input('nhan y de dong y cap nhat dung luong: ')
        
        if lc_cn_dl == 'y':
            dung_luong=float(input('nhap gia tri moi cua dung luong: '))
        lc_cn_th = (input('nhan y de dong y cap nhat thoi han: '))
        
        if lc_cn_th == 'y':
            thoi_han= int(input('nhap thoi han moi de cap nhat: '))
        # luu thong tin xuong
        du_lieu[ma_goi]=[gia,dung_luong,thoi_han]
        print('them moi thanh cong')
    else:
        print('ma goi chua ton tai vui long nhap chuc nang them moi')


def dltb_goi_cuoc(du_lieu):
    print('{:10}{:10}'.format('Ma goi', 'DLTB'))
    for k,v in du_lieu.items():
          print('{:10}{:10}'.format(k,str((v[1])/(v[2]))))

# chuong trinh chinh 
goi_cuoc={'D3':[15000,3,3],'DT30':[30000,7,7],'M50':[50000,1.2,30]}
while True:
    print('Qly các gói cước di dộng')
    print('1. xem các gói cước')
    print('2. thêm gói cước mới')
    print('3. cập nhật lại thông tin gói cước')
    print('4. tính dung lượng/ngày của các gói cước')
    tac_vu=input('chon 1 tac vu tuong ung: ')
    if tac_vu =='1':
        xem_goi_cuoc(goi_cuoc)
    elif tac_vu == '2':
        them_goi_cuoc(goi_cuoc)
   
    elif tac_vu == '3':
        cap_nhat_goi_cuoc(goi_cuoc)
    elif tac_vu == '4':
        dltb_goi_cuoc(goi_cuoc) 
    else:
        print('thoat ung dung')
        break
    
   
   
    

     