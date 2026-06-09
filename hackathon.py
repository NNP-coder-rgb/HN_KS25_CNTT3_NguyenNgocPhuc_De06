info_room = [
    {'id':'BK001',
     'name_room':'Phòng Thảo Luận A',
     'name':'Phòng Marketing',
     'info':(9,12)
    }
]


def phan_loai(total_hour):
    if total_hour < 2:
        return 'Ngắn'
    elif total_hour < 4:
        return 'Tiêu chuẩn'
    elif total_hour < 6:
        return 'Dài'
    else:
        return 'Quá tải(Cần xem lại)'
    
def display(info_room):
    if info_room == []:
        print('Danh sách hiện tại đang trống!')
    else:
        print('--- DANH SÁCH LỊCH ĐẶT ---')
        print(f"{'Mã BK':<5} | {'Tên phòng':<20} | {'Người đặt':<30} | {'Giờ bắt đầu':<15} | {'Giờ kết thúc':<15} | {'Thời lượng':<12} | {'Phân loại'}")
        print('-'*130)
        for item in info_room:
            start = item['info'][0]
            end = item['info'][1]
            total_hour = end - start
            rank = phan_loai(total_hour)
            print(f'{item['id']:<5} | {item['name_room']:<20} | {item['name']:<30} | {item['info'][0]:<15} | {item['info'][1]:<15} | {total_hour:<12} | {rank}')

def add(info_room):
    found = 0
    print('--- THÊM LỊCH ĐẶT ---')
    id_input = input('Nhập vào mã: ').strip().upper()
    if id_input == "":
        print('Mã không được để trống')
    else:
        for item in info_room:
            if id_input == item['id']:
                found = 1
                print('Mã không được trùng, vui lòng kiểm tra lại')
                break
        if found == 0:
            name_room_input = input('Nhập vào tên phòng: ').strip().title()
            if name_room_input == "":
                print('Tên phòng không được để trống')
            else:
                name_input = input('Nhập vào tên người đặt: ').strip().title()
                if name_input == "":
                    print('Tên người đặt không được để trống')
                else:
                    try:
                        start = int(input('Nhập vào giờ bắt đầu: '))
                        if start < 0 or start >= 24:
                            print('Giờ đặt phải thuộc khoảng từ 0 - 24')
                    except:
                        print('Dữ liệu nhập không hợp lệ')
                    else:
                        try:
                            end = int(input('Nhập vào giờ kết thúc: '))
                            if end < 0 or end >= 24:
                                print('Giờ kết thúc phải thuộc khoảng từ 0 - 24')
                        except:
                            print('Dữ liệu nhập không hợp lệ')
                        else:
                            new = {
                                'id':id_input,
                                'name_room':name_room_input,
                                'name':name_input,
                                'info':(start, end)
                            }

                            info_room.append(new)

                            print('Đã thêm lịch đặt thành công!')


def update(info_room):
    found_update = 0
    print('--- CẬP NHẬT THÔNG TIN LỊCH ĐẶT ---')
    id_input = input('Nhập vào mã: ').strip().upper()
    if id_input == "":
        print('Mã không được để trống')
    else:
        for item in info_room:
            if id_input == item['id']:
                found_update = 1
                name_room_input = input('Nhập vào tên phòng mới: ').strip().title()
            if name_room_input == "":
                print('Tên phòng không được để trống')
            else:
                try:
                    start = int(input('Nhập vào giờ bắt đầu mới: '))
                    if start < 0 or start >= 24:
                        print('Giờ đặt phải thuộc khoảng từ 0 - 24')
                except:
                    print('Dữ liệu nhập không hợp lệ')
                else:
                    try:
                        end = int(input('Nhập vào giờ kết thúc mới: '))
                        if end < 0 or end >= 24:
                            print('Giờ kết thúc phải thuộc khoảng từ 0 - 24')
                    except:
                        print('Dữ liệu nhập không hợp lệ')
                    else:
                        item['name_room'] = name_room_input
                        item['info'] = (start, end)

                        print('Cập nhật tông tin thành công!')
        if found_update == 0:
            print('Không tìm thấy lịch đặt cần cập nhật')

def delete(info_room):
    found_delete = 0
    print('--- XÓA/HỦY THÔNG TIN LỊCH ĐẶT ---')
    id_input = input('Nhập vào mã: ').strip().upper()
    if id_input == "":
        print('Mã không được để trống')
    else:
        for item in info_room:
            if id_input == item['id']:
                found_delete = 1
                confirm = input('Bạn có chắc chắn muốn xóa hoặc hủy lịch đặt không(Y/N): ').strip().upper()
                if confirm == 'Y':    
                    info_room.remove(item)
                    print('Xóa/Hủy lịch thành công ra khỏi danh sách!')
                elif confirm == 'N':
                    print('Đã hủy thao tác xóa')
                else:
                    print('Lựa chọn của bạn không hợp lệ!')
        if found_delete == 0:
            print('không tìm thấy lịch đặt cần xóa')

def search(info_room):
    search_input = input('Nhập vào mã BK hoặc tên phòng bạn muốn tim kiếm: ').strip().title
    result = []

    for item in info_room:
        if search_input in item['id'] or search_input in item['name_room']:
            result.append(item)
    
    if result:
        print('Kết quả tìm kiếm: ')
        display(result)
    else:
        print('Không tìm thấy kết quả hợp lệ')

def thong_ke(info_room):
    count1 = 0
    count2 = 0
    count3 = 0
    count4 = 0

    for item in info_room:
        start = item['info'][0]
        end = item['info'][1]
        total_hour = end - start
        rank = phan_loai(total_hour)

        if rank == "Ngắn":
            count1 += 1
        elif rank == "Tiêu chuẩn":
            count2 += 1
        elif rank == "Dài":
            count3 += 1
        else:
            count4 += 1
    print(f'Xếp loại thời lượng: ')
    print(f'Ngắn:  {count1}')
    print(f'Tiêu chuẩn: {count2}')
    print(f'Dài: {count3}')
    print(f'Quá tải: {count4}')

def main():
    option = ''
    while option != '8':
        print()
        print('========================================')
        print('                 MENU')
        print('========================================')
        print('1. Hiển thị danh sách lịch đặt')
        print('2. Đăng ký lịch đặt phòng mới')
        print('3. Cập nhật thông tin lịch hẹn')
        print('4. Hủy/Xóa lịch đặt phòng')
        print('5. Tìm kiếm lịch đặt phòng')
        print('6. Thống kê mật độ sử dụng')
        print('7. Phân loại khung giờ tự động')
        print('8. Thoát chương trình')

        option = input('Nhập vào lựa chọn của bạn(1-8): ')

        match option:
            case '1':
                print()
                display(info_room)
                print()
            case '2':
                print()
                add(info_room)
                print()
            case '3':
                print()
                update(info_room)
                print()
            case '4':
                print()
                delete(info_room)
                print()
            case '5':
                print()
                search(info_room)
                print()
            case '6':
                print()
                thong_ke(info_room)
            case '7':
                print()
                for item in info_room:
                    start = item['info'][0]
                    end = item['info'][1]
                    total_hour = end - start
                    phan_loai(total_hour)
                    print('total_hour < 2: Ngắn')
                    print('total_hour 2-4: Tiêu chuẩn')
                    print('total_hour 4-6: Dài')
                    print('total_hour > 6: Quá tải')
            case '8':
                print('Cảm ơn bạn đã sử dụng chương tình!')
            case _:
                print('Lựa chọn của bạn không hợp lệ, vui lòng nhập lại lựa chọn từ 1-8.')

main()