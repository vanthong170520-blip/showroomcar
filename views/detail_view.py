import flet as ft

def show_detail(page: ft.Page, xe, on_back):
    page.clean()
    page.scroll = ft.ScrollMode.AUTO
    page.bgcolor = "#1E1E24"  # Giữ tông màu tối đồng bộ với Gara Home
    
    thong_so = xe.get("thong_so", {})
    gia_niemyet = xe['gia_niem_yet']
    
    # KẾT QUẢ TÍNH TOÁN CẨM NANG GIÁ
    txt_truoc_ba = ft.Text("0 đ", weight=ft.FontWeight.BOLD, color="white")
    txt_bien_so = ft.Text("0 đ", weight=ft.FontWeight.BOLD, color="white")
    txt_dang_kiem = ft.Text("90,000 đ", weight=ft.FontWeight.BOLD, color="white") # Phí mặc định
    txt_tong_cong = ft.Text("0 đ", size=22, weight=ft.FontWeight.BOLD, color="#FCA311")
    
    def tinh_gia(e):
        khu_vuc = dropdown_tinh.value
        ty_le_thue = 0.12 if khu_vuc in ["Hà Nội", "TP.HCM"] else 0.10
        tien_thue = int(gia_niemyet * ty_le_thue)
        phi_bien = 20000000 if khu_vuc in ["Hà Nội", "TP.HCM"] else 1000000
        
        # Tổng chi phí lăn bánh thực tế
        tong_lan_banh = gia_niemyet + tien_thue + phi_bien + 90000
        
        txt_truoc_ba.value = f"{tien_thue:,} đ"
        txt_bien_so.value = f"{phi_bien:,} đ"
        txt_tong_cong.value = f"{tong_lan_banh:,} đ"
        page.update()

    dropdown_tinh = ft.Dropdown(
        label="Chọn Nơi Đăng Ký Biển Số",
        label_style=ft.TextStyle(color="#FDFDFF"),
        options=[
            ft.dropdown.Option("Hà Nội"),
            ft.dropdown.Option("TP.HCM"),
            ft.dropdown.Option("Đà Nẵng"),
            ft.dropdown.Option("Hải Phòng"),
            ft.dropdown.Option("Cần Thơ"),
            ft.dropdown.Option("An Giang"),
            ft.dropdown.Option("Bà Rịa - Vũng Tàu"),
            ft.dropdown.Option("Bắc Giang"),
            ft.dropdown.Option("Bắc Kạn"),
            ft.dropdown.Option("Bạc Liêu"),
            ft.dropdown.Option("Bắc Ninh"),
            ft.dropdown.Option("Bến Tre"),
            ft.dropdown.Option("Bình Dương"),
            ft.dropdown.Option("Bình Định"),
            ft.dropdown.Option("Bình Phước"),
            ft.dropdown.Option("Bình Thuận"),
            ft.dropdown.Option("Cà Mau"),
            ft.dropdown.Option("Cao Bằng"),
            ft.dropdown.Option("Đắk Lắk"),
            ft.dropdown.Option("Đắk Nông"),
            ft.dropdown.Option("Điện Biên"),
            ft.dropdown.Option("Đồng Nai"),
            ft.dropdown.Option("Đồng Tháp"),
            ft.dropdown.Option("Gia Lai"),
            ft.dropdown.Option("Hà Giang"),
            ft.dropdown.Option("Hà Nam"),
            ft.dropdown.Option("Hà Tĩnh"),
            ft.dropdown.Option("Hải Dương"),
            ft.dropdown.Option("Hậu Giang"),
            ft.dropdown.Option("Hòa Bình"),
            ft.dropdown.Option("Hưng Yên"),
            ft.dropdown.Option("Khánh Hòa"),
            ft.dropdown.Option("Kiên Giang"),
            ft.dropdown.Option("Kon Tum"),
            ft.dropdown.Option("Lai Châu"),
            ft.dropdown.Option("Lâm Đồng"),
            ft.dropdown.Option("Lạng Sơn"),
            ft.dropdown.Option("Lào Cai"),
            ft.dropdown.Option("Long An"),
            ft.dropdown.Option("Nam Định"),
            ft.dropdown.Option("Nghệ An"),
            ft.dropdown.Option("Ninh Bình"),
            ft.dropdown.Option("Ninh Thuận"),
            ft.dropdown.Option("Phú Thọ"),
            ft.dropdown.Option("Phú Yên"),
            ft.dropdown.Option("Quảng Bình"),
            ft.dropdown.Option("Quảng Nam"),
            ft.dropdown.Option("Quảng Ngãi"),
            ft.dropdown.Option("Quảng Ninh"),
            ft.dropdown.Option("Quảng Trị"),
            ft.dropdown.Option("Sóc Trăng"),
            ft.dropdown.Option("Sơn La"),
            ft.dropdown.Option("Tây Ninh"),
            ft.dropdown.Option("Thái Bình"),
            ft.dropdown.Option("Thái Nguyên"),
            ft.dropdown.Option("Thanh Hóa"),
            ft.dropdown.Option("Thừa Thiên Huế"),
            ft.dropdown.Option("Tiền Giang"),
            ft.dropdown.Option("Trà Vinh"),
            ft.dropdown.Option("Tuyên Quang"),
            ft.dropdown.Option("Vĩnh Long"),
            ft.dropdown.Option("Vĩnh Phúc"),
            ft.dropdown.Option("Yên Bái"),
            ft.dropdown.Option("Tỉnh Thành Khác"),
        ],
        bgcolor="#2A2A32",
        border_color="#3A3A42",
        color="white",
        focused_border_color="#FCA311",
    )
    setattr(dropdown_tinh, "on_change", tinh_gia)

    # HÀM TẠO THẺ THÔNG SỐ TRONG CẨM NANG
    def tao_o_thong_so(icon, tieu_de, gia_tri):
        return ft.Container(
            content=ft.Row(controls=[
                ft.Icon(icon, color="#FCA311", size=24),
                ft.Column(controls=[
                    ft.Text(tieu_de, size=11, color="#A0A0A5"),
                    ft.Text(gia_tri, size=14, weight=ft.FontWeight.BOLD, color="white")
                ], spacing=1)
            ]),
            bgcolor="#2A2A32",
            padding=ft.Padding(12),
            border_radius=8,
            border=ft.Border(top=ft.BorderSide(1, "#3A3A42"), bottom=ft.BorderSide(1, "#3A3A42"), left=ft.BorderSide(1, "#3A3A42"), right=ft.BorderSide(1, "#3A3A42")),
            col={"sm": 6, "md": 3}  # Chia lưới 4 cột trên màn hình máy tính
        )

    # GIAO DIỆN KHU VỰC CHI TIẾT
    page.add(
        # Nút quay lại kiểu Sport
        ft.TextButton(
            content=ft.Row(controls=[ft.Icon(ft.Icons.ARROW_BACK_IOS_NEW, size=14), ft.Text("QUAY LẠI GARA", weight=ft.FontWeight.BOLD)], spacing=5),
            style=ft.ButtonStyle(color="#A0A0A5"),
            on_click=lambda e: on_back()
        ),
        
        # Tiêu đề Xe lớn
        ft.Container(
            content=ft.Column(controls=[
                ft.Text(f"{xe['hang_xe'].upper()} {xe['ten_xe'].upper()}", size=28, weight=ft.FontWeight.BOLD, color="white"),
                ft.Text(f"Phiên bản: {xe['phien_ban']} | Danh mục phân tích kỹ thuật", size=13, color="#FCA311"),
            ]),
            padding=ft.Padding(top=10, bottom=20)
        ),
        
        # 📑 PHẦN 1: CẨM NANG THÔNG SỐ KỸ THUẬT (Dạng lưới Dashboard ô tô)
        ft.Text("📋 BẢNG THÔNG SỐ CƠ BẢN:", size=14, weight=ft.FontWeight.BOLD, color="#A0A0A5"),
        ft.ResponsiveRow(controls=[
            tao_o_thong_so(ft.Icons.DIRECTIONS_CAR, "ĐỘNG CƠ", thong_so.get('dong_co', 'N/A')),
            tao_o_thong_so(ft.Icons.SETTINGS, "HỘP SỐ", thong_so.get('hop_so', 'N/A')),
            tao_o_thong_so(ft.Icons.EVENT_SEAT, "SỐ CHỖ NGỒI", thong_so.get('so_cho', '5 chỗ')),
            tao_o_thong_so(ft.Icons.LOCAL_GAS_STATION, "NHIÊN LIỆU", thong_so.get('nhien_lieu', 'Xăng')),
        ], spacing=15),
        
        ft.Divider(color="#3A3A42", height=40),
        
        # 🧮 PHẦN 2: DỰ TOÁN CHI PHÍ LĂN BÁNH
        ft.Text("💰 DỰ TOÁN BẢNG GIÁ LĂN BÁNH:", size=14, weight=ft.FontWeight.BOLD, color="#A0A0A5"),
        ft.Container(height=5),
        dropdown_tinh,
        ft.Container(height=10),
        
        # Bảng hóa đơn tối giản sang trọng
        ft.Container(
            content=ft.Column(controls=[
                ft.Row(controls=[ft.Text("Giá niêm yết nhà máy:", color="#A0A0A5"), ft.Text(f"{gia_niemyet:,} đ", color="white", weight=ft.FontWeight.BOLD)]),
                ft.Row(controls=[ft.Text("Thuế trước bạ áp dụng:", color="#A0A0A5"), txt_truoc_ba]),
                ft.Row(controls=[ft.Text("Phí cấp biển số:", color="#A0A0A5"), txt_bien_so]),
                ft.Row(controls=[ft.Text("Phí đăng kiểm & Đường bộ:", color="#A0A0A5"), txt_dang_kiem]),
                ft.Divider(color="#3A3A42"),
                ft.Row(controls=[
                    ft.Text("TỔNG CHI PHÍ DỰ KIẾN LĂN BÁNH:", weight=ft.FontWeight.BOLD, color="white", size=15), 
                    txt_tong_cong
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ], spacing=10),
            padding=ft.Padding(20),
            bgcolor="#2A2A32",
            border_radius=10,
            border=ft.Border(top=ft.BorderSide(1, "#3A3A42"), bottom=ft.BorderSide(1, "#3A3A42"), left=ft.BorderSide(1, "#3A3A42"), right=ft.BorderSide(1, "#3A3A42"))
        )
    )
    page.update()   