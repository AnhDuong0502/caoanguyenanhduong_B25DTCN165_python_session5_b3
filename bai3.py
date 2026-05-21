classrooms = int(input('Số lượng phòng học cần kiểm tra :' ))
if classrooms <= 0:
    print('Số Lượng phòng học không hợp lệ')
    exit()
for l in range(1,classrooms+1):
    print(f'\n Phòng học{l}: ')
    row=int(input('Số hàng ghế của từng phòng: '))
    chair_each_row=int(input('Số ghế trên mỗi hàng: '))
    if row <=0 or chair_each_row<=0:
        print('Dữ liệu phòng ko hợp lệ.Bỏ qua phòng này')
        continue
    if row >10 or chair_each_row >10:
        print('Phòng quá lớn.Dừng nhập dữ liệu')
        break

    for i in range(row):
        for j in range(chair_each_row):
            print('*', end='')
        print()