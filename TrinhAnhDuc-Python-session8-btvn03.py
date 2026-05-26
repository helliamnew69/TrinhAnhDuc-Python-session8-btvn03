sender_name = ""
sender_phone = ""
pickup_address = ""

receiver_name = ""
receiver_phone = ""
delivery_address = ""

note = ""

while True:

    print("\n===== HE THONG QUAN LY DON HANG GRAB =====")
    print("1. Nhap du lieu don hang")
    print("2. Chuan hoa ma don hang")
    print("3. An so dien thoai")
    print("4. Tim kiem va thay the ghi chu")
    print("5. Thoat")

    choice = input("Nhap lua chon cua ban: ").strip()

    match choice:

        case "1":

            sender_name = input("Ten nguoi gui: ").strip()
            sender_phone = input("SDT nguoi gui: ").strip()
            pickup_address = input("Dia chi lay hang: ").strip()

            receiver_name = input("Ten nguoi nhan: ").strip()
            receiver_phone = input("SDT nguoi nhan: ").strip()
            delivery_address = input("Dia chi giao hang: ").strip()

            note = input("Ghi chu giao hang: ").strip()

            if sender_name == "":
                print("Ten nguoi gui khong duoc bo trong")
                continue

            if receiver_name == "":
                print("Ten nguoi nhan khong duoc bo trong")
                continue

            if note == "":
                print("Ghi chu khong duoc bo trong")
                continue

            sender_name = sender_name.title()
            receiver_name = receiver_name.title()

            print("\n===== BAO CAO DON HANG =====")
            print("Nguoi gui:", sender_name)
            print("Nguoi nhan:", receiver_name)
            print("Dia chi lay:", pickup_address)
            print("Dia chi giao:", delivery_address)

            print("Ghi chu:", note)
            print("Do dai ghi chu:", len(note))
            print("So tu:", len(note.split()))
            print("Chu thuong:", note.lower())
            print("Chu hoa:", note.upper())

        case "2":

            order_code = input("Nhap ma don hang: ").strip()

            order_code = order_code.upper()
            order_code = order_code.replace(" ", "-")

            if not order_code.startswith("GRAB-"):
                order_code = "GRAB-" + order_code

            print("Ma don hang chuan hoa:", order_code)

        case "3":

            if sender_phone == "" or receiver_phone == "":
                print("Chua co du lieu so dien thoai")
                continue

            if not sender_phone.isdigit():
                print("So dien thoai nguoi gui khong hop le")
                continue

            if not receiver_phone.isdigit():
                print("So dien thoai nguoi nhan khong hop le")
                continue

            if len(sender_phone) != 10:
                print("So dien thoai nguoi gui phai co dung 10 ky tu")
                continue

            if len(receiver_phone) != 10:
                print("So dien thoai nguoi nhan phai co dung 10 ky tu")
                continue

            hidden_sender = sender_phone[:3] + "*****" + sender_phone[-2:]
            hidden_receiver = receiver_phone[:3] + "*****" + receiver_phone[-2:]

            print("SDT nguoi gui:", hidden_sender)
            print("SDT nguoi nhan:", hidden_receiver)

        case "4":

            if note == "":
                print("Chua co ghi chu giao hang de tim kiem")
                continue

            old_word = input("Nhap tu khoa can tim: ").strip()
            new_word = input("Nhap tu khoa thay the: ").strip()

            count_word = note.count(old_word)

            if count_word > 0:
                note = note.replace(old_word, new_word)

                print("So lan xuat hien:", count_word)
                print("Ghi chu moi:", note)

            else:
                print("Khong tim thay tu khoa")

        case "5":

            print("Thoat chuong trinh")
            break

        case _:

            print("Lua chon khong hop le, vui long nhap lai!")