#CHÀO MỪNG
print ("*** WELCOME TO CALCULALTION SOFTWARE ***")
print ("=== V1.0 ===")
print ("CREATED BY PHAT")

print ("***GOD BLESS COCHINCHINE***")
#KEY OFF DEV

player_password = "123ABC"
input ("Nhấn Enter Để Tiếp Tục")
k = "0123456789Ta"
print ("--- ĐANG KHỞI ĐỘNG ---")
def password():
    global k
    global player_password
    
    so_lan = 3
    login = False
    for i in range (3):
        pass_key = input("Vui Lòng Nhập Mật Khẩu Của Bạn:" )
        if pass_key == player_password:
            print("Đăng Nhập thành công!")
            login = True
            break # Thoát vòng lặp ngay vì đã đúng
        else:
            so_lan = 2 - i
            print("Sai Mật Khẩu!")
            if so_lan > 0:
                print(f"Vui lòng nhập lại! Số Lần Bạn Có Thể Nhập Còn: {so_lan} lần\n")
    
    # Vòng lặp kết thúc (chạy hết 3 lần) mà login vẫn là False thì xử lý ở đây
    if not login:
        print("\n" + "="*40)
        print("Vui Lòng Liên Hệ Dev Để Lấy Recovery Key!")
        print("Đang Out...")
        print("Lấy Recovery thông qua email: tuanjbvn@gmail.com")
        input("Nhấp Enter Để Tiếp Tục Tiến Trình ...")
       
        
        exit()
    return True

loginsuccess = password()
if loginsuccess:
    print ("--- PHẦN MỀM ĐANG KHỞI ĐỘNG---")
    input("PRESS ENTER ")
    print ("ĐÃ KHỞI CHẠY...!")

def tu():

    print ("")

tu()

tu()





#Menu

while True:

    print ("Phần Mềm Tính Toán")

    print ("vui lòng chọn 1", "dể đổi độ C --> độ F")

    print ("vui lòng chọn 2", "để tính BMI")

    print ("vui lòng chọn 3", "để đổi độ F --> độ C")

    print ("vui lòng chọn 4" , "để tính số tiền điện", "đơn vị: kwh" )

    #lựa chọn

    user= int(input("Nhập 1/2/3/4 để chọn chế độ (Choose Mode):" ))

    if user == 1:

        print ("bạn đã chọn bảng tính đổi độ C --> độ F ")

    elif user == 2:

        print ("bạn đã chọn bảng tính BMI (Calculation BMI system)")

    elif user == 3:

        print ("bạn đã chọn bảng đổi độ F --> độ C")
    
    elif user == 4:
        print ("Bạn Đã Chọn Tánh Năng Tính Tiền Điện/Nước (You have selected the electricity/water billing feature.)")
    
    elif user == 5:
        print ("Bạn Đã Chọn Tính Năng Tính Lãi Suất Tiết Kiệm(You have selected the savings interest rate calculation feature.)")

    else:

        print ( "Error!")

        print (   "Vui lòng chọn 1 hoặc 2 hoặc 3 hoặc 4 hoặc 5 để sử dụng chương trình,vui lòng Restart lại Chương trình để sử dụng")
        print ("Phần Mềm Hiện Đang Là V1.0 Nên Không Có Lựa Chọn 5 (Software Version:V1.0...So There's No Mode 5)")
        input("PRESS ENTER TO CONTINUE....")
        continue

    #bảng tính độ C --> độ F

    if user == 1:

        C = float(input("Vui Lòng nhập số mà bạn muốn qui đổi:" ))

        F = (C * 1.8) + 32

        if F <= 32:

            print ("nhiệt độ:", C , "độ C", "Nhiệt độ: rất lạnh")

        elif F <= 50:

            print ("nhiệt độ:", C , "độ C", "Nhiệt độ: lạnh")

        elif F <= 70:

            print ("nhiệt độ:", C , "độ C", "Nhiệt độ: dễ chịu")

        elif F <= 80:

            print ("nhiệt độ:", C , "độ C", "Nhiệt độ: Ấm Áp")

        elif F <= 95:

           print ("nhiệt độ:", C , "độ C", "Nhiệt độ: Nóng")

        else:

            print ("nhiệt độ:" , C , "độ C", "Rất Nóng! Không An Toàn Cho Con Người!")

    #bảng tính BMI

    elif user == 2:

        print ("Bảng Tính BMI")

        print ("khi dùng chữ số thập phân,vui lòng dùng dấu . (chấm)  thay vì ,(phẩy) để tránh chương trình bị lỗi!")

        Cannang = float(input("Nhập cân nặng (kg):" ))

        Chieucao = float(input("Nhập chiều cao (m):" ))

        BMI = Cannang/(Chieucao * Chieucao)

        print ("BMI của bạn là:", BMI , "kg/m²")

        #phân tách chỉ số

        if BMI < 17:

                print ("BMI thuộc loại : rất ốm")

        elif BMI < 22:

                print ("BMI thuộc loại:ốm")

        elif BMI < 28:

            print ("BMI của bạn thuộc loại: vừa")

        else:

            print ("BMI của bạn thuộc loại : Béo Phì")

    #Khuyến nghị

        print ("chúng tui có các khuyến nghị sau")

        if BMI < 17:

                print("nên ăn nhiêu rau,thịt để bổ sung chất dinh dưỡng", "như vậy rất ốm sẽ gây khá nhiều bất lợi")

        elif BMI < 28:

                print ("Cân nặng lí tưởng")

        else:

                print("Nếu cứ tiếp tục như vậy,bạn sẽ gặp rất nhiều vấn đề về sức khỏe,như tim mạch,...")

    #bảng đổi F --> C

    elif user == 3:

        F = float(input("Vui lòng nhập độ F mà bạn muốn qui đổi:"))

        C = (F-32)/1.8

        

        print (C , "Độ C")

        if C <= 12:

            print ("mức nhiệt : rất lạnh")

        elif C <= 19:

            print ("mức nhiệt: lạnh")

        elif C <= 22:

            print ("mức nhiệt: ổn")

        elif C <= 30:

            print ("mức nhiệt: khá nóng")

        elif C <= 37:

            print ("rất nóng")

        else:

            print ("độ nóng nguy hiểm")
    elif user == 4:
        print ("YOU ARE USING CALCULATION METHOD SYSTEM ")
        print ("ALL RIGHT RESERVED JUST FOR FUN! YOU CAN CHANGE ANYTHING YOU WANT")
        print ("THIS PROGRAMME HAS MIT LICENSE! SO DONT WORRY!")
        print ("THANK YOU FOR USING MY PROGRAMME!")
        print ("")
        input ("Press Enter To Continue...")
        print ("Cách Tính Tại CHXHCNVN (Calculation Method in the Socialist Republic of Vietnam)")
        print ("Enter your country")
        input ("WHICH IS YOUR COUNTRY:" )
        print ("Idc where you are! Just for fun! Have a nice day!")
        def tinhtiendien(dientieuthu,giatien1kWh):
            gia_bac = [1893, 1956, 2271, 2860, 3197, 3302] 
    
            if dientieuthu <= 50:
                print ("Giá Điện tiêu thụ" , dientieuthu , "kwh")
                return dientieuthu * gia_bac[0]
                
            elif dientieuthu <= 100:
                print ("Giá Điện tiêu thụ" , dientieuthu , "kwh")
                return (50 * gia_bac[0]) + (dientieuthu - 50) * gia_bac[1]
            




    print ("cảm ơn quí khách đã sử dụng chương trình thử nghiệm nầy!")

    print ("nếu có bất kì feed back nào,vui lòng gởi email tới:tuanjbvn@gmail.com","để được hỗ trợ!")

    

    #Phần out app

    def dongapp():

        print ("Phần mềm đã xử lí xong rồi!")



    dongapp()

    quyet_dinh_cua_user = input ("Vui lòng nhập 1 hoặc 2 để ở lại hoặc thoát phần mềm").strip().upper()

    if quyet_dinh_cua_user == "2":

        print ("user đã quyết định đóng" )

        print ("Closing", "@")

        break

    elif quyet_dinh_cua_user == "1":

        print ("user chọn ở lại")

        print ("Restarting", "@")

        continue
print ("This App Was Created By Phat" , "Email:tuanjbvn@gmail.com")
print ("If you have any questions! Dont Ask Me! Thanks")
input ("Press Enter To Continue...")
print("Before the programme close! I just wanna say: God Bless Yall! Amen.")
input("Press Enter To Leave The Programme:...")
print ("Leaving.....")
print ("Thanks For Using This Goddamn Programme Of Mine!")