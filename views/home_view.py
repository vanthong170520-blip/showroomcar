import flet as ft
import threading  
import time
import os

# ============= CẤU HÌNH GROK API (xAI) =============
# Cách 1 (khuyến nghị): đặt biến môi trường XAI_API_KEY trước khi chạy app.
# Cách 2: dán trực tiếp API key của bạn vào chuỗi bên dưới (thay "" bằng key thật).
XAI_API_KEY = os.environ.get("XAI_API_KEY", "")
XAI_MODEL = os.environ.get("XAI_MODEL", "grok-4.3")
XAI_API_URL = "https://api.x.ai/v1/chat/completions"

def show_home(page: ft.Page, on_select_xe, on_logout=None, user_info=None):
    page.clean()
    page.scroll = ft.ScrollMode.AUTO
    page.bgcolor = "#15151a"
    
    # BỘ DATA MẪU DỰ PHÒNG MỞ RỘNG (>=10 xe cho mỗi hãng), ảnh chọn từ Unsplash
    danh_sach_xe_goc = [
        # Toyota (10 mẫu)
        {"id": 1, "hang_xe": "Toyota", "ten_xe": "Vios", "phien_ban": "1.5G CVT", "loai_xe": "Xe Xăng", "gia_niem_yet": 545000000, "hinh_anh": "https://images.unsplash.com/photo-1617788138017-80ad40651399?w=900"},
        {"id": 2, "hang_xe": "Toyota", "ten_xe": "Corolla Cross", "phien_ban": "1.8V Hybrid", "loai_xe": "Hybrid", "gia_niem_yet": 860000000, "hinh_anh": "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?w=900"},
        {"id": 3, "hang_xe": "Toyota", "ten_xe": "Camry", "phien_ban": "2.0Q", "loai_xe": "Xe Xăng", "gia_niem_yet": 1040000000, "hinh_anh": "https://images.unsplash.com/photo-1549921296-3f2ad5fdb61f?w=900"},
        {"id": 4, "hang_xe": "Toyota", "ten_xe": "Fortuner", "phien_ban": "2.4L 4x2 AT", "loai_xe": "Xe Xăng", "gia_niem_yet": 1120000000, "hinh_anh": "https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?w=900"},
        {"id": 5, "hang_xe": "Toyota", "ten_xe": "Innova", "phien_ban": "2.0E", "loai_xe": "Xe Xăng", "gia_niem_yet": 848000000, "hinh_anh": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=900"},
        {"id": 6, "hang_xe": "Toyota", "ten_xe": "Raize", "phien_ban": "1.0 Turbo", "loai_xe": "Xe Xăng", "gia_niem_yet": 545000000, "hinh_anh": "https://images.unsplash.com/photo-1549921295-3f2ad5fdb61e?w=900"},
        {"id": 7, "hang_xe": "Toyota", "ten_xe": "Wigo", "phien_ban": "1.2MT", "loai_xe": "Xe Xăng", "gia_niem_yet": 392000000, "hinh_anh": "https://images.unsplash.com/photo-1483721310020-03333e577078?w=900"},
        {"id": 8, "hang_xe": "Toyota", "ten_xe": "Avanza", "phien_ban": "1.5MT", "loai_xe": "Xe Xăng", "gia_niem_yet": 512000000, "hinh_anh": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?w=900"},
        {"id": 9, "hang_xe": "Toyota", "ten_xe": "Yaris", "phien_ban": "1.5G", "loai_xe": "Xe Xăng", "gia_niem_yet": 630000000, "hinh_anh": "https://images.unsplash.com/photo-1525609004556-c46c7d6cf023?w=900"},
        {"id": 10, "hang_xe": "Toyota", "ten_xe": "Prius", "phien_ban": "Hybrid", "loai_xe": "Hybrid", "gia_niem_yet": 990000000, "hinh_anh": "https://images.unsplash.com/photo-1525609004556-0dc96b2d94f4?w=900"},

        # Hyundai (10 mẫu)
        {"id": 11, "hang_xe": "Hyundai", "ten_xe": "Ioniq 5", "phien_ban": "Prestige", "loai_xe": "Xe Điện", "gia_niem_yet": 1300000000, "hinh_anh": "https://images.unsplash.com/photo-1605559424843-9e4c228bf1c2?w=900"},
        {"id": 12, "hang_xe": "Hyundai", "ten_xe": "Santa Fe", "phien_ban": "2.2L Premium", "loai_xe": "Xe Dầu", "gia_niem_yet": 1199000000, "hinh_anh": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=900"},
        {"id": 13, "hang_xe": "Hyundai", "ten_xe": "Tucson", "phien_ban": "2.0L Deluxe", "loai_xe": "Xe Xăng", "gia_niem_yet": 860000000, "hinh_anh": "https://images.unsplash.com/photo-1493238792000-8113da705763?w=900"},
        {"id": 14, "hang_xe": "Hyundai", "ten_xe": "Kona", "phien_ban": "1.6L Turbo", "loai_xe": "Xe Xăng", "gia_niem_yet": 763000000, "hinh_anh": "https://images.unsplash.com/photo-1503736334956-4c8f8e92946d?w=900"},
        {"id": 15, "hang_xe": "Hyundai", "ten_xe": "Creta", "phien_ban": "1.5L Premium", "loai_xe": "Xe Xăng", "gia_niem_yet": 720000000, "hinh_anh": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?w=900"},
        {"id": 16, "hang_xe": "Hyundai", "ten_xe": "Elantra", "phien_ban": "1.6L Sport", "loai_xe": "Xe Xăng", "gia_niem_yet": 750000000, "hinh_anh": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=900"},
        {"id": 17, "hang_xe": "Hyundai", "ten_xe": "Staria", "phien_ban": "Premium", "loai_xe": "Xe Xăng", "gia_niem_yet": 1549000000, "hinh_anh": "https://images.unsplash.com/photo-1525609004556-c46c7d6cf023?w=900"},
        {"id": 18, "hang_xe": "Hyundai", "ten_xe": "Porter", "phien_ban": "125PS", "loai_xe": "Xe Dầu", "gia_niem_yet": 530000000, "hinh_anh": "https://images.unsplash.com/photo-1549921296-3f2ad5fdb61f?w=900"},
        {"id": 19, "hang_xe": "Hyundai", "ten_xe": "Grand i10", "phien_ban": "1.2MT", "loai_xe": "Xe Xăng", "gia_niem_yet": 415000000, "hinh_anh": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?w=900"},
        {"id": 20, "hang_xe": "Hyundai", "ten_xe": "Accent", "phien_ban": "1.4MT", "loai_xe": "Xe Xăng", "gia_niem_yet": 499000000, "hinh_anh": "https://images.unsplash.com/photo-1605559424843-9e4c228bf1c2?w=900"},

        # VinFast (10 mẫu, bổ sung nhiều xe điện)
        {"id": 21, "hang_xe": "VinFast", "ten_xe": "VF 8", "phien_ban": "Plus", "loai_xe": "Xe Điện", "gia_niem_yet": 1259000000, "hinh_anh": "https://images.unsplash.com/photo-1698059902326-80f4f9f4d715?w=900"},
        {"id": 22, "hang_xe": "VinFast", "ten_xe": "VF 9", "phien_ban": "Eco", "loai_xe": "Xe Điện", "gia_niem_yet": 1590000000, "hinh_anh": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=900"},
        {"id": 23, "hang_xe": "VinFast", "ten_xe": "VF e34", "phien_ban": "Standard", "loai_xe": "Xe Điện", "gia_niem_yet": 590000000, "hinh_anh": "https://images.unsplash.com/photo-1605559424843-9e4c228bf1c2?w=900"},
        {"id": 24, "hang_xe": "VinFast", "ten_xe": "VF e36", "phien_ban": "Plus", "loai_xe": "Xe Điện", "gia_niem_yet": 899000000, "hinh_anh": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=900"},
        {"id": 25, "hang_xe": "VinFast", "ten_xe": "VF 5", "phien_ban": "Base", "loai_xe": "Xe Điện", "gia_niem_yet": 749000000, "hinh_anh": "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?w=900"},
        {"id": 26, "hang_xe": "VinFast", "ten_xe": "VF 7", "phien_ban": "Deluxe", "loai_xe": "Xe Điện", "gia_niem_yet": 1199000000, "hinh_anh": "https://images.unsplash.com/photo-1503736334956-4c8f8e92946d?w=900"},
        {"id": 27, "hang_xe": "VinFast", "ten_xe": "Fadil", "phien_ban": "Base", "loai_xe": "Xe Xăng", "gia_niem_yet": 429000000, "hinh_anh": "https://images.unsplash.com/photo-1493238792000-8113da705763?w=900"},
        {"id": 28, "hang_xe": "VinFast", "ten_xe": "Lux A2.0", "phien_ban": "Premium", "loai_xe": "Xe Xăng", "gia_niem_yet": 1290000000, "hinh_anh": "https://images.unsplash.com/photo-1549921296-3f2ad5fdb61f?w=900"},
        {"id": 29, "hang_xe": "VinFast", "ten_xe": "Lux SA2.0", "phien_ban": "Base", "loai_xe": "Xe Xăng", "gia_niem_yet": 1699000000, "hinh_anh": "https://images.unsplash.com/photo-1525609004556-c46c7d6cf023?w=900"},
        {"id": 30, "hang_xe": "VinFast", "ten_xe": "President", "phien_ban": "Luxury", "loai_xe": "Xe Xăng", "gia_niem_yet": 1799000000, "hinh_anh": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?w=900"},
    ]

    theme_mode = "dark"

    def get_theme_colors():
        if theme_mode == "light":
            return {
                "page_bg": "#F7F8FC",
                "surface": "#FFFFFF",
                "surface_alt": "#F2F4F8",
                "border": "#DCE2EA",
                "text": "#111827",
                "muted": "#6B7280",
                "accent": "#FCA311",
                "accent_text": "#111827",
                "card_bg": "#FFFFFF",
                "card_border": "#E5E7EB",
                "chip_bg": "#EEF2F7",
                "chip_text": "#374151",
            }
        return {
            "page_bg": "#15151a",
            "surface": "#1F1F24",
            "surface_alt": "#1A1A20",
            "border": "#2D2D35",
            "text": "#FFFFFF",
            "muted": "#A0A0A5",
            "accent": "#FCA311",
            "accent_text": "#15151a",
            "card_bg": "#1F1F24",
            "card_border": "#2D2D35",
            "chip_bg": "#1F1F24",
            "chip_text": "#A0A0A5",
        }

    def apply_theme():
        nonlocal theme_mode
        colors = get_theme_colors()
        page.theme_mode = ft.ThemeMode.LIGHT if theme_mode == "light" else ft.ThemeMode.DARK
        page.bgcolor = colors["page_bg"]
        try:
            page.update()
        except Exception:
            pass

    hang_da_chon = []
    loai_dang_chon = "Tất cả"
    tinh_thanh_chon = "Hà Nội"
    compare_list = []
    banner_index = 0

    def tinh_nhanh_lan_banh(gia_ny, tinh_thanh):
        try:
            base = int(float(str(gia_ny).replace(",", "").strip()))
            ty_le_thue = 0.12 if tinh_thanh in ["Hà Nội", "TP.HCM"] else 0.10
            phi_bien = 20000000 if tinh_thanh in ["Hà Nội", "TP.HCM"] else 1000000
            return base + int(base * ty_le_thue) + phi_bien + 90000
        except:
            return 0

    def format_money(value):
        try:
            return f"{int(value):,} đ"
        except Exception:
            return "0 đ"

    # ---------- Bổ sung thông tin kiểu thẻ xe VinFast: dòng xe / số chỗ / quãng đường / giá KM ----------
    def _phan_khuc_xe(xe):
        ten = str(xe.get("ten_xe", "")).lower()
        loai_xe_str = str(xe.get("loai_xe", "")).lower()
        if any(k in ten for k in ["fortuner", "santa fe", "vf 9", "vf9", "president", "innova", "staria", "lux sa"]):
            return "SUV/MPV cỡ lớn", 7
        if any(k in ten for k in ["vios", "accent", "elantra", "wigo", "grand i10", "fadil", "avanza", "yaris", "camry", "lux a"]):
            return "Sedan/Hatchback", 5
        if "điện" in loai_xe_str:
            return "SUV điện", 5
        return "SUV/Crossover", 5

    def thong_tin_vf(xe):
        dong_xe_mac_dinh, so_cho_mac_dinh = _phan_khuc_xe(xe)
        try:
            gia_ny_num = int(float(str(xe.get("gia_niem_yet", 0)).replace(",", "").strip()))
        except Exception:
            gia_ny_num = 0
        gia_km = xe.get("gia_km")
        if not gia_km:
            gia_km = max(int((gia_ny_num * 0.95) // 1000000 * 1000000), 0)
        la_xe_dien = "điện" in str(xe.get("loai_xe", "")).lower()
        quang_duong = xe.get("quang_duong_km")
        if la_xe_dien and not quang_duong:
            quang_duong = min(300 + int(gia_ny_num / 50000000) * 15, 650)
        return {
            "dong_xe": xe.get("dong_xe", dong_xe_mac_dinh),
            "so_cho": xe.get("so_cho", so_cho_mac_dinh),
            "quang_duong_km": quang_duong,
            "gia_km": gia_km,
            "la_xe_dien": la_xe_dien,
        }

    # ================= 1. HỆ THỐNG TAB TÙY CHỈNH AN TOÀN =================
    tab_hien_tai = "showroom"
    current_brand = None
    theme = get_theme_colors()

    tab_showroom_text = ft.Text("🚗 SHOWROOM", weight=ft.FontWeight.BOLD, size=14, color="white")
    tab_user_text = ft.Text("👤 THÔNG TIN CÁ NHÂN", weight=ft.FontWeight.BOLD, size=14, color="#A0A0A5")

    btn_tab_showroom = ft.TextButton(
        content=tab_showroom_text,
        on_click=lambda e: chuyen_tab("showroom"),
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=0)),
    )
    btn_tab_user = ft.TextButton(
        content=tab_user_text,
        on_click=lambda e: chuyen_tab("user"),
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=0)),
    )

    khu_vuc_chua_noi_dung = ft.Container(expand=True, padding=ft.Padding(top=10))
    content_switcher = ft.AnimatedSwitcher(
        content=ft.Container(),
        transition=ft.AnimatedSwitcherTransition.SCALE,
        duration=300,
        reverse_duration=300,
    )
    khu_vuc_chua_noi_dung.content = content_switcher

    def chuyen_tab(ten_tab):
        nonlocal tab_hien_tai
        tab_hien_tai = ten_tab

        if ten_tab == "showroom":
            tab_showroom_text.color = theme["text"]
            tab_user_text.color = theme["muted"]
            content_switcher.content = giao_dien_showroom
        else:
            tab_user_text.color = theme["text"]
            tab_showroom_text.color = theme["muted"]
            content_switcher.content = giao_dien_user

        try:
            content_switcher.update()
            page.update()
        except Exception:
            pass

    # ================= 2. THÀNH PHẦN GIAO DIỆN SHOWROOM =================
    row_loai_xe = ft.Row(scroll=ft.ScrollMode.AUTO, spacing=10)
    grid_danh_sach_xe = ft.ResponsiveRow(spacing=20)
    status_indicator = ft.Text("🔄 Đang khởi tạo...", color="#FCA311", size=12, italic=True)
    brand_tabs_row = ft.Row(scroll=ft.ScrollMode.AUTO, spacing=10)
    brand_info_panel = ft.Container(padding=ft.Padding(16), border_radius=12)
    compare_panel = ft.Container(content=ft.Text("Chọn tối đa 3 xe để so sánh", color=theme["muted"], size=12), padding=0)

    search_input = ft.TextField(
        hint_text="Tìm nhanh dòng xe hoặc chọn hãng...",
        prefix_icon=ft.Icons.SEARCH_ROUNDED,
        bgcolor="#1F1F24", color="white", border_color="#2D2D35", focused_border_color="#FCA311",
        border_radius=12, content_padding=15, expand=True,
        on_change=lambda e: cap_nhat_giao_dien_xe()
    )

    danh_sach_tinh_thanh = [
        "Hà Nội", "TP.HCM", "Đà Nẵng", "Hải Phòng", "Cần Thơ", "An Giang",
        "Bà Rịa - Vũng Tàu", "Bắc Giang", "Bắc Kạn", "Bạc Liêu", "Bắc Ninh", "Bến Tre",
        "Bình Dương", "Bình Định", "Bình Phước", "Bình Thuận", "Cà Mau", "Cao Bằng",
        "Đắk Lắk", "Đắk Nông", "Điện Biên", "Đồng Nai", "Đồng Tháp", "Gia Lai",
        "Hà Giang", "Hà Nam", "Hà Tĩnh", "Hải Dương", "Hậu Giang", "Hòa Bình",
        "Hưng Yên", "Khánh Hòa", "Kiên Giang", "Kon Tum", "Lai Châu", "Lâm Đồng",
        "Lạng Sơn", "Lào Cai", "Long An", "Nam Định", "Nghệ An", "Ninh Bình",
        "Ninh Thuận", "Phú Thọ", "Phú Yên", "Quảng Bình", "Quảng Nam", "Quảng Ngãi",
        "Quảng Ninh", "Quảng Trị", "Sóc Trăng", "Sơn La", "Tây Ninh", "Thái Bình",
        "Thái Nguyên", "Thanh Hóa", "Thừa Thiên Huế", "Tiền Giang", "Trà Vinh",
        "Tuyên Quang", "Vĩnh Long", "Vĩnh Phúc", "Yên Bái", "Tỉnh Thành Khác",
    ]

    dropdown_tinh_thanh = ft.Dropdown(
        label="Chọn tỉnh/thành",
        bgcolor="#E3E3EE",
        color="white",
        border_color="#2D2D35",
        focused_border_color="#FCA311",
        width=260,
        value=tinh_thanh_chon,
        options=[ft.dropdown.Option(x) for x in danh_sach_tinh_thanh],
    )
    setattr(dropdown_tinh_thanh, "on_select", lambda e: on_chon_tinh_thanh(e.control.value))

    def on_chon_tinh_thanh(value):
        nonlocal tinh_thanh_chon
        tinh_thanh_chon = value or "Hà Nội"
        cap_nhat_giao_dien_xe()

    def toggle_theme(e):
        nonlocal theme_mode
        theme_mode = "light" if theme_mode == "dark" else "dark"
        show_home(page, on_select_xe=on_select_xe, on_logout=on_logout, user_info=user_info)

    brand_details = {
        "Toyota": {
            "title": "Toyota - Tinh hoa Nhật Bản",
            "summary": "Toyota nổi tiếng bởi độ bền bỉ, tiết kiệm nhiên liệu và hệ thống bảo hành mạnh mẽ. Dòng xe phù hợp gia đình, dịch vụ sau bán hàng rộng khắp.",
            "highlight": [
                "Công nghệ Hybrid tối ưu",
                "Tiết kiệm nhiên liệu hàng đầu",
                "Độ bền cao, chi phí bảo trì thấp",
                "Mạng lưới dịch vụ rộng khắp Việt Nam"
            ],
            "top_models": [
                {"name": "Vios", "tag": "Bestseller", "price": "545 triệu"},
                {"name": "Corolla Cross", "tag": "SUV gia đình", "price": "860 triệu"},
                {"name": "Camry", "tag": "Sedan hạng D", "price": "1.04 tỷ"},
            ],
            "tagline": "Dòng xe bền, tiết kiệm và dễ tiếp cận cho mọi gia đình Việt.",
            "mission": "Mang đến sản phẩm đáng tin cậy, dễ bảo dưỡng và chi phí sở hữu hợp lý.",
            "image": "https://images.unsplash.com/photo-1549921296-3f2ad5fdb61f?w=900",
        },
        "Hyundai": {
            "title": "Hyundai - Công nghệ, thiết kế trẻ trung",
            "summary": "Hyundai mang đến thiết kế Sensous Sports, công nghệ an toàn SmartSense và nhiều lựa chọn từ xe điện đến SUV. Giá cạnh tranh, phù hợp khách hàng hiện đại.",
            "highlight": [
                "Thiết kế cá tính, nhiều trang bị",
                "Hệ thống an toàn chủ động hiện đại",
                "Giá cạnh tranh trong phân khúc",
                "Nhiều lựa chọn từ EV đến SUV"
            ],
            "top_models": [
                {"name": "Ioniq 5", "tag": "Xe điện", "price": "1.3 tỷ"},
                {"name": "Santa Fe", "tag": "SUV gia đình", "price": "1.2 tỷ"},
                {"name": "Tucson", "tag": "Crossover", "price": "860 triệu"},
            ],
            "tagline": "Công nghệ thông minh, thiết kế thời thượng cho khách hàng hiện đại.",
            "mission": "Tạo ra những mẫu xe đa dụng, an toàn và dễ tiếp cận với công nghệ cao.",
            "image": "https://images.unsplash.com/photo-1605559424843-9e4c228bf1c2?w=900",
        },
        "VinFast": {
            "title": "VinFast - Xe Việt, hướng đến tương lai",
            "summary": "VinFast tập trung vào xe điện, dịch vụ chăm sóc khách hàng, và chiến lược xe thông minh. Đây là lựa chọn cho người muốn xe Việt Nam với công nghệ mới.",
            "highlight": [
                "Xe điện thuần EV và công nghệ pin hiện đại",
                "Chính sách ưu đãi, bảo hành lớn",
                "Thiết kế đậm chất Việt Nam",
                "Hệ sinh thái sạc và dịch vụ thương hiệu mới"
            ],
            "top_models": [
                {"name": "VF 8", "tag": "SUV điện", "price": "1.259 tỷ"},
                {"name": "VF 9", "tag": "SUV cao cấp", "price": "1.59 tỷ"},
                {"name": "Fadil", "tag": "Hatchback đô thị", "price": "429 triệu"},
            ],
            "tagline": "Xe Việt với tham vọng toàn cầu, sẵn sàng cho kỷ nguyên điện.",
            "mission": "Xây dựng hệ sinh thái xe điện thông minh, dễ sở hữu và thân thiện với người dùng.",
            "image": "https://images.unsplash.com/photo-1698059902326-80f4f9f4d715?w=900",
        },
    }

    def tao_trang_hang(hang):
        details = brand_details.get(hang, {})
        top_models = details.get("top_models", [])
        highlight_items = details.get("highlight", [])

        return ft.Column([
            ft.Row([ 
                ft.Column([ 
                    ft.Text(details.get("title", hang), size=24, weight=ft.FontWeight.BOLD, color=theme["accent"]),
                    ft.Text(details.get("summary", ""), size=13, color=theme["muted"]),
                    ft.Container(height=10),
                    ft.Row([
                        ft.Container(
                            content=ft.Column([
                                ft.Text("Tagline", size=11, weight=ft.FontWeight.BOLD, color=theme["text"]),
                                ft.Text(details.get("tagline", ""), size=12, color=theme["muted"])
                            ], spacing=6),
                            bgcolor=theme["surface_alt"],
                            padding=ft.Padding(16),
                            border_radius=12,
                            expand=True,
                        ),
                        ft.Container(
                            content=ft.Column([
                                ft.Text("Ưu đãi khi mua tại showroom", size=11, weight=ft.FontWeight.BOLD, color=theme["text"]),
                                ft.Text(details.get("mission", ""), size=12, color=theme["muted"])
                            ], spacing=6),
                            bgcolor=theme["surface_alt"],
                            padding=ft.Padding(16),
                            border_radius=12,
                            expand=True,
                        )
                    ], spacing=12),
                    ft.Container(height=12),
                    ft.Row([
                        ft.Container(
                            content=ft.Row([
                                ft.Icon(ft.Icons.PHONE_IN_TALK_ROUNDED, color=theme["accent_text"], size=16),
                                ft.Text("GỌI TƯ VẤN MUA XE", color=theme["accent_text"], weight=ft.FontWeight.BOLD, size=12),
                            ], spacing=6, alignment=ft.MainAxisAlignment.CENTER),
                            bgcolor=theme["accent"], padding=ft.Padding(left=14, top=10, right=14, bottom=10), border_radius=8,
                            on_click=lambda e: thong_bao_nhanh("📞 Gọi ngay Hotline 1900 6363 để được tư vấn miễn phí!"),
                            ink=True,
                        ),
                        ft.Container(
                            content=ft.Row([
                                ft.Icon(ft.Icons.EVENT_AVAILABLE_ROUNDED, color=theme["text"], size=16),
                                ft.Text("ĐẶT LỊCH LÁI THỬ", color=theme["text"], weight=ft.FontWeight.BOLD, size=12),
                            ], spacing=6, alignment=ft.MainAxisAlignment.CENTER),
                            bgcolor=theme["surface_alt"], padding=ft.Padding(left=14, top=10, right=14, bottom=10), border_radius=8,
                            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
                            on_click=lambda e, h=hang: mo_dialog_lai_thu(h),
                            ink=True,
                        ),
                    ], spacing=10),
                ], expand=True),
                ft.Container(
                    content=ft.Image(src=details.get("image", "https://images.unsplash.com/photo-1549921296-3f2ad5fdb61f?w=900"), fit=ft.BoxFit.COVER),
                    width=360,
                    height=260,
                    border_radius=18,
                    clip_behavior=ft.ClipBehavior.HARD_EDGE,
                )
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(height=16),
            ft.Text("🔥 Điểm mạnh nổi bật", size=14, weight=ft.FontWeight.BOLD, color=theme["text"]),
            ft.Column([
                ft.Row([ft.Icon(ft.Icons.CHECK, size=16, color=theme["accent"]), ft.Text(item, size=12, color=theme["muted"])], spacing=8)
                for item in highlight_items
            ], spacing=8),
            ft.Container(height=16),
            ft.Text("🚘 Top mẫu xe tiêu biểu", size=14, weight=ft.FontWeight.BOLD, color=theme["text"]),
            ft.ResponsiveRow([
                ft.Container(
                    content=ft.Column([
                        ft.Text(model["name"], size=13, weight=ft.FontWeight.BOLD, color=theme["text"]),
                        ft.Text(model["tag"], size=11, color=theme["muted"]),
                        ft.Text(model["price"], size=12, weight=ft.FontWeight.BOLD, color=theme["accent"])
                    ], spacing=8),
                    bgcolor=theme["surface_alt"],
                    padding=ft.Padding(16),
                    border_radius=14,
                    width=280,
                ) for model in top_models
            ], spacing=12),
            ft.Container(height=24),
            ft.Row([
                ft.TextButton("← Về showroom", on_click=lambda e: cap_nhat_tro_ve_showroom(), style=ft.ButtonStyle(color=theme["accent"])),
                ft.Text("Chọn model và so sánh trực tiếp trong showroom bất cứ lúc nào.", size=12, color=theme["muted"])
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
        ], spacing=16)

    def cap_nhat_tro_ve_showroom():
        nonlocal current_brand, hang_da_chon
        current_brand = None
        hang_da_chon = []
        content_switcher.content = giao_dien_showroom
        cap_nhat_giao_dien_xe()

    def toggle_compare(xe):
        nonlocal compare_list
        xe_id = xe.get("id")
        if any(item.get("id") == xe_id for item in compare_list):
            compare_list = [item for item in compare_list if item.get("id") != xe_id]
        elif len(compare_list) < 3:
            compare_list.append(xe)
        cap_nhat_giao_dien_xe()

    def clear_compare(e=None):
        nonlocal compare_list
        compare_list = []
        cap_nhat_giao_dien_xe()

    def ve_lai_bo_loc():
        danh_sach_hang = ["Tất cả", "Toyota", "Hyundai", "VinFast"]
        brand_tabs_row.controls.clear()

        def tao_nut_hang(hang, is_active):
            dem_xe = sum(1 for xe in danh_sach_xe_goc if hang == "Tất cả" or str(xe.get("hang_xe", "")) == hang)
            if hang == "Tất cả":
                mau_vien = "#FCA311"
                bg_color = "#2C2A1F"
                txt_color = "#FCA311"
                icon_brand = ft.Icons.FILTER_LIST
            elif hang == "Toyota":
                mau_vien = "#E53935"
                bg_color = "#2A1717"
                txt_color = "#FF8A80"
                icon_brand = ft.Icons.BUILD_CIRCLE_OUTLINED
            elif hang == "Hyundai":
                mau_vien = "#1E88E5"
                bg_color = "#121D2C"
                txt_color = "#90CAF9"
                icon_brand = ft.Icons.AIRPORT_SHUTTLE
            else:
                mau_vien = "#43A047"
                bg_color = "#14261A"
                txt_color = "#A5D6A7"
                icon_brand = ft.Icons.ELECTRIC_CAR

            if is_active:
                bg_color = theme["surface"]
                txt_color = theme["accent"]
                mau_vien = theme["accent"]

            chip = ft.Container(
                content=ft.Row([
                    ft.Icon(icon_brand, size=15, color=txt_color),
                    ft.Text(f"{hang} ({dem_xe})", color=txt_color, weight=ft.FontWeight.BOLD, size=12)
                ], spacing=6),
                padding=ft.Padding(left=12, top=8, right=12, bottom=8),
                bgcolor=bg_color,
                border_radius=20,
                border=ft.Border(top=ft.BorderSide(1, mau_vien), bottom=ft.BorderSide(1, mau_vien), left=ft.BorderSide(1, mau_vien), right=ft.BorderSide(1, mau_vien)),
                on_click=lambda e, h=hang: chon_hang_xe(h),
                ink=True,
            )

            def xu_ly_hover(e):
                if e.data == "true":
                    chip.bgcolor = "#2A2A32"
                    chip.border = ft.Border(top=ft.BorderSide(1, "#FCA311"), bottom=ft.BorderSide(1, "#FCA311"), left=ft.BorderSide(1, "#FCA311"), right=ft.BorderSide(1, "#FCA311"))
                else:
                    chip.bgcolor = bg_color
                    chip.border = ft.Border(top=ft.BorderSide(1, mau_vien), bottom=ft.BorderSide(1, mau_vien), left=ft.BorderSide(1, mau_vien), right=ft.BorderSide(1, mau_vien))
                try:
                    page.update()
                except Exception:
                    pass

            setattr(chip, "on_hover", xu_ly_hover)
            return chip

        for hang in danh_sach_hang:
            is_active = (hang == "Tất cả" and not hang_da_chon) or (hang in hang_da_chon)
            chip = tao_nut_hang(hang, is_active)
            brand_tabs_row.controls.append(chip)

        danh_sach_loai = ["Tất cả"] + sorted(list(set([str(xe.get("loai_xe", "Xe Xăng")) for xe in danh_sach_xe_goc])))
        row_loai_xe.controls.clear()
        for loai in danh_sach_loai:
            is_active = (loai == loai_dang_chon)
            icon_loai = ft.Icons.ELECTRIC_CAR if "điện" in loai.lower() else (ft.Icons.AUTO_AWESOME if "hybrid" in loai.lower() else ft.Icons.LOCAL_GAS_STATION)
            if loai == "Tất cả": icon_loai = ft.Icons.FILTER_LIST

            mau_vien_loai = "#4CAF50" if is_active else "#2D2D35"
            row_loai_xe.controls.append(
                ft.Container(
                    content=ft.Row([
                        ft.Icon(icon_loai, size=14, color="#4CAF50" if is_active else "#A0A0A5"),
                        ft.Text(loai, color="#4CAF50" if is_active else "#A0A0A5", weight=ft.FontWeight.BOLD, size=12)
                    ], spacing=5),
                    padding=ft.Padding(left=12, top=6, right=12, bottom=6),
                    bgcolor="#1A241C" if is_active else "#1F1F24",
                    border_radius=10,
                    border=ft.Border(top=ft.BorderSide(1, mau_vien_loai), bottom=ft.BorderSide(1, mau_vien_loai), left=ft.BorderSide(1, mau_vien_loai), right=ft.BorderSide(1, mau_vien_loai)),
                    on_click=lambda e, l=loai: chon_loai_xe(l),
                    ink=True,
                )
            )

    def chon_hang_xe(hang):
        nonlocal hang_da_chon, loai_dang_chon, current_brand
        if hang == "Tất cả":
            current_brand = None
            hang_da_chon = []
            content_switcher.content = giao_dien_showroom
        elif hang in brand_details:
            current_brand = hang
            hang_da_chon = [hang]
            content_switcher.content = tao_trang_hang(hang)
        else:
            current_brand = None
            hang_da_chon = []
            content_switcher.content = giao_dien_showroom
        loai_dang_chon = "Tất cả"
        try:
            content_switcher.update()
        except Exception:
            pass
        cap_nhat_giao_dien_xe()

    def chon_loai_xe(loai):
        nonlocal loai_dang_chon
        loai_dang_chon = loai
        cap_nhat_giao_dien_xe()

    def cap_nhat_giao_dien_xe():
        nonlocal theme
        theme = get_theme_colors()
        ve_lai_bo_loc()
        tu_khoa = search_input.value.lower().strip() if search_input.value else ""
        grid_danh_sach_xe.controls.clear()
        ket_qua_hien_thi = []

        for xe in danh_sach_xe_goc:
            hang_xe = str(xe.get("hang_xe", "Khác"))
            loai_xe = str(xe.get("loai_xe", "Xe Xăng"))
            ten_xe = str(xe.get("ten_xe", "Chưa rõ"))
            phien_ban = str(xe.get("phien_ban", "Tiêu chuẩn"))
            hinh_anh_xe = str(xe.get("hinh_anh", ""))

            if not hinh_anh_xe or "http" not in hinh_anh_xe:
                hinh_anh_xe = "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=600"

            dk_hang = (not hang_da_chon) or (hang_xe in hang_da_chon)
            dk_loai = (loai_dang_chon == "Tất cả" or loai_xe == loai_dang_chon)
            dk_tim = (tu_khoa in ten_xe.lower() or tu_khoa in hang_xe.lower() or tu_khoa in phien_ban.lower())

            if dk_hang and dk_loai and dk_tim:
                ket_qua_hien_thi.append(xe)
                gia_ny = xe.get("gia_niem_yet", 0)
                gia_lb = tinh_nhanh_lan_banh(gia_ny, tinh_thanh_chon)
                mau_nhan_loai = "#4CAF50" if "điện" in loai_xe.lower() else ("#2196F3" if "hybrid" in loai_xe.lower() else "#A0A0A5")
                vf_info = thong_tin_vf(xe)
                gia_km = vf_info["gia_km"]
                co_giam_gia = gia_km and gia_km < gia_ny

                compare_selected = any(item.get("id") == xe.get("id") for item in compare_list)
                dat_coc_btn = ft.Container(
                    content=ft.Row([
                        ft.Icon(ft.Icons.LOCK_CLOCK_ROUNDED, color=theme["accent_text"], size=15),
                        ft.Text("ĐẶT CỌC", color=theme["accent_text"], weight=ft.FontWeight.BOLD, size=12),
                    ], alignment=ft.MainAxisAlignment.CENTER, spacing=5),
                    bgcolor=theme["accent"],
                    padding=ft.Padding(left=10, top=10, right=10, bottom=10),
                    border_radius=8,
                    alignment=ft.Alignment.CENTER,
                    expand=True,
                    on_click=lambda e, x=xe: mo_dialog_dat_coc(None, x),
                    ink=True,
                )
                detail_btn = ft.Container(
                    content=ft.Row([
                        ft.Icon(ft.Icons.INFO_OUTLINE_ROUNDED, color=theme["text"], size=15),
                        ft.Text("XEM CHI TIẾT", color=theme["text"], weight=ft.FontWeight.BOLD, size=12),
                    ], alignment=ft.MainAxisAlignment.CENTER, spacing=5),
                    bgcolor=theme["surface_alt"],
                    padding=ft.Padding(left=10, top=10, right=10, bottom=10),
                    border_radius=8,
                    border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
                    alignment=ft.Alignment.CENTER,
                    expand=True,
                    on_click=lambda e, x=xe: on_select_xe(x) if on_select_xe else None,
                    ink=True,
                )
                compare_btn = ft.Container(
                    content=ft.Row([
                        ft.Icon(ft.Icons.SWAP_HORIZ_ROUNDED, color="white", size=15),
                        ft.Text("SO SÁNH" if not compare_selected else "ĐÃ CHỌN", color="white", weight=ft.FontWeight.BOLD, size=12),
                    ], alignment=ft.MainAxisAlignment.CENTER, spacing=5),
                    bgcolor="#4CAF50" if compare_selected else theme["surface_alt"],
                    padding=ft.Padding(left=10, top=8, right=10, bottom=8),
                    border_radius=8,
                    alignment=ft.Alignment.CENTER,
                    width=10000,
                    on_click=lambda e, x=xe: toggle_compare(x),
                    ink=True,
                )

                # Hàng thông số nhanh kiểu VinFast: Dòng xe / Số chỗ / Quãng đường (hoặc Nhiên liệu)
                cot_thong_so = [
                    ft.Column([
                        ft.Text("Dòng xe", size=10, color=theme["muted"]),
                        ft.Text(vf_info["dong_xe"], size=12, weight=ft.FontWeight.BOLD, color=theme["text"]),
                    ], spacing=2, expand=True, horizontal_alignment=ft.CrossAxisAlignment.START),
                    ft.Column([
                        ft.Text("Số chỗ ngồi", size=10, color=theme["muted"]),
                        ft.Text(f"{vf_info['so_cho']} chỗ", size=12, weight=ft.FontWeight.BOLD, color=theme["text"]),
                    ], spacing=2, expand=True, horizontal_alignment=ft.CrossAxisAlignment.START),
                ]
                if vf_info["la_xe_dien"] and vf_info["quang_duong_km"]:
                    cot_thong_so.append(
                        ft.Column([
                            ft.Text("Quãng đường", size=10, color=theme["muted"]),
                            ft.Text(f"{vf_info['quang_duong_km']} km", size=12, weight=ft.FontWeight.BOLD, color="#4CAF50"),
                        ], spacing=2, expand=True, horizontal_alignment=ft.CrossAxisAlignment.START)
                    )
                else:
                    cot_thong_so.append(
                        ft.Column([
                            ft.Text("Nhiên liệu", size=10, color=theme["muted"]),
                            ft.Text(loai_xe, size=12, weight=ft.FontWeight.BOLD, color=theme["text"]),
                        ], spacing=2, expand=True, horizontal_alignment=ft.CrossAxisAlignment.START)
                    )

                # Hàng giá kiểu VinFast: giá gốc gạch ngang (nếu có KM) + giá bán từ
                gia_row_controls = []
                if co_giam_gia:
                    gia_row_controls.append(ft.Text(format_money(gia_ny), size=12, color=theme["muted"], style=ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH)))
                gia_row_controls.append(ft.Text(format_money(gia_km if co_giam_gia else gia_ny), size=17, weight=ft.FontWeight.BOLD, color=theme["accent"]))

                card = ft.Container(
                    content=ft.Column([
                        ft.Stack([
                            ft.Image(src=hinh_anh_xe, height=180, fit=ft.BoxFit.COVER, border_radius=ft.BorderRadius(top_left=12, top_right=12, bottom_left=0, bottom_right=0)),
                            ft.Container(
                                content=ft.Text(loai_xe.upper(), size=9, weight=ft.FontWeight.BOLD, color="white"),
                                bgcolor=mau_nhan_loai,
                                padding=ft.Padding(left=8, top=4, right=8, bottom=4),
                                border_radius=5,
                                top=10,
                                left=10,
                            ),
                            ft.Container(
                                content=ft.Text(phien_ban, size=10, weight=ft.FontWeight.BOLD, color="white"),
                                bgcolor="rgba(21, 21, 26, 0.85)",
                                padding=ft.Padding(left=8, top=4, right=8, bottom=4),
                                border_radius=8,
                                top=10,
                                right=10,
                            ),
                        ]),
                        ft.Container(
                            content=ft.Column([
                                ft.Row([
                                    ft.Text(ten_xe, size=17, weight=ft.FontWeight.BOLD, color=theme["text"]),
                                    ft.Container(
                                        content=ft.Text(hang_xe.upper(), size=9, weight=ft.FontWeight.BOLD, color=theme["accent"]),
                                        border=ft.Border(top=ft.BorderSide(1, theme["accent"]), bottom=ft.BorderSide(1, theme["accent"]), left=ft.BorderSide(1, theme["accent"]), right=ft.BorderSide(1, theme["accent"])),
                                        padding=ft.Padding(left=6, top=2, right=6, bottom=2),
                                        border_radius=4,
                                    )
                                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                ft.Text(f"{hang_xe} • {phien_ban}", size=12, color=theme["muted"]),
                                ft.Container(height=6),
                                ft.Container(
                                    content=ft.Row(cot_thong_so, spacing=6),
                                    bgcolor=theme["surface_alt"],
                                    border_radius=8,
                                    padding=ft.Padding(left=10, top=8, right=10, bottom=8),
                                ),
                                ft.Divider(color=theme["border"], height=14),
                                ft.Row([
                                    ft.Text("Giá bán từ", size=11, color=theme["muted"]),
                                    ft.Row(gia_row_controls, spacing=8),
                                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                ft.Row([
                                    ft.Text("Lăn bánh:", size=11, color=theme["muted"]),
                                    ft.Text(format_money(gia_lb), size=12, color="#4CAF50", weight=ft.FontWeight.BOLD)
                                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                ft.Row([ft.Icon(ft.Icons.CARD_GIFTCARD_ROUNDED, size=13, color=theme["accent"]), ft.Text("Ưu đãi phụ kiện + hỗ trợ trả góp 0đ", size=11, color=theme["accent"])], spacing=6),
                                ft.Container(height=8),
                                ft.Row([dat_coc_btn, detail_btn], spacing=8),
                                ft.Container(height=6),
                                compare_btn,
                            ], spacing=6),
                            padding=ft.Padding(left=15, top=15, right=15, bottom=15)
                        )
                    ], spacing=0),
                    bgcolor=theme["card_bg"],
                    border_radius=12,
                    border=ft.Border(top=ft.BorderSide(1, theme["card_border"]), bottom=ft.BorderSide(1, theme["card_border"]), left=ft.BorderSide(1, theme["card_border"]), right=ft.BorderSide(1, theme["card_border"])),
                    col={"sm": 12, "md": 6, "lg": 4},
                    ink=True,
                )
                grid_danh_sach_xe.controls.append(card)

        if not ket_qua_hien_thi:
            grid_danh_sach_xe.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Icon(ft.Icons.SEARCH_OFF_ROUNDED, size=48, color="#FCA311"),
                        ft.Text("Không tìm thấy mẫu xe phù hợp", size=18, weight=ft.FontWeight.BOLD, color="white"),
                        ft.Text("Hãy thử đổi bộ lọc hoặc từ khóa tìm kiếm khác", size=13, color="#A0A0A5")
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8),
                    padding=ft.Padding(24),
                    bgcolor="#1A1A20",
                    border_radius=12,
                    border=ft.Border(top=ft.BorderSide(1, "#2D2D35"), bottom=ft.BorderSide(1, "#2D2D35"), left=ft.BorderSide(1, "#2D2D35"), right=ft.BorderSide(1, "#2D2D35")),
                    col={"sm": 12, "md": 12, "lg": 12},
                )
            )

        if hang_da_chon:
            danh_hang_text = ", ".join(hang_da_chon)
        else:
            danh_hang_text = "Tất cả"
        status_indicator.value = f"🔎 Hiển thị {len(ket_qua_hien_thi)} mẫu xe • {danh_hang_text} • {tinh_thanh_chon}"
        status_indicator.color = "#4CAF50" if ket_qua_hien_thi else "#E63946"

        if len(hang_da_chon) == 1:
            brand = hang_da_chon[0]
            details = brand_details.get(brand, {})
            top_models = details.get("top_models", [])
            feature_items = details.get("highlight", [])

            brand_info_panel.content = ft.Column([
                ft.Text(details.get("title", f"{brand} Showroom"), size=18, weight=ft.FontWeight.BOLD, color=theme["accent"]),
                ft.Text(details.get("summary", "Khám phá thông tin chi tiết hãng xe."), size=12, color=theme["muted"]),
                ft.Row([
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Top mẫu xe", size=12, weight=ft.FontWeight.BOLD, color=theme["text"]),
                            ft.Column([
                                ft.Text(f"• {model['name']} — {model['tag']} ({model['price']})", size=11, color=theme["muted"]) for model in top_models
                            ], spacing=4)
                        ], spacing=8),
                        bgcolor=theme["surface_alt"],
                        padding=ft.Padding(16),
                        border_radius=12,
                        expand=True,
                    ),
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Ưu điểm nổi bật", size=12, weight=ft.FontWeight.BOLD, color=theme["text"]),
                            ft.Column([
                                ft.Row([ft.Icon(ft.Icons.CHECK, size=14, color=theme["accent"]), ft.Text(item, size=11, color=theme["muted"])], spacing=8)
                                for item in feature_items
                            ], spacing=6)
                        ], spacing=8),
                        bgcolor=theme["surface_alt"],
                        padding=ft.Padding(16),
                        border_radius=12,
                        expand=True,
                    )
                ], spacing=12),
                ft.Container(height=8),
                ft.Row([
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Thiết kế", size=12, weight=ft.FontWeight.BOLD, color=theme["text"]),
                            ft.Text(details.get("summary", ""), size=11, color=theme["muted"])
                        ], spacing=6),
                        bgcolor=theme["surface_alt"],
                        padding=ft.Padding(14),
                        border_radius=12,
                        expand=True,
                    ),
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Phù hợp với", size=12, weight=ft.FontWeight.BOLD, color=theme["text"]),
                            ft.Text(details.get("tagline", "Dành cho người dùng ưu tiên chất lượng và trải nghiệm."), size=11, color=theme["muted"])
                        ], spacing=6),
                        bgcolor=theme["surface_alt"],
                        padding=ft.Padding(14),
                        border_radius=12,
                        expand=True,
                    )
                ], spacing=12)
            ], spacing=14)
            brand_info_panel.bgcolor = theme["surface"]
            brand_info_panel.border = ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"]))
        elif len(hang_da_chon) > 1:
            brand_info_panel.content = ft.Column([
                ft.Text("So sánh nhiều hãng", size=14, weight=ft.FontWeight.BOLD, color=theme["accent"]),
                ft.Text(f"Đang so sánh: {', '.join(hang_da_chon)}", size=12, color=theme["muted"]),
                ft.Text("Chế độ so sánh hiển thị các mẫu xe tương ứng bên dưới.", size=11, color=theme["muted"]),
            ], spacing=8)
            brand_info_panel.bgcolor = theme["surface_alt"]
            brand_info_panel.border = ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"]))
        else:
            brand_info_panel.content = ft.Column([
                ft.Text("Chọn một hãng để xem giao diện riêng", size=14, weight=ft.FontWeight.BOLD, color=theme["accent"]),
                ft.Text("Chọn Toyota, Hyundai hoặc VinFast để hiển thị thông tin chi tiết của hãng cùng mẫu xe nổi bật và đặc điểm riêng.", size=12, color=theme["muted"]),
            ], spacing=8)
            brand_info_panel.bgcolor = theme["surface_alt"]
            brand_info_panel.border = ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"]))
        if compare_list:
            compare_items = []
            for xe in compare_list:
                compare_items.append(
                    ft.Container(
                        content=ft.Column([
                            ft.Text(xe.get("ten_xe", ""), weight=ft.FontWeight.BOLD, color=theme["text"], size=13),
                            ft.Text(f"{xe.get('hang_xe', '')} • {xe.get('phien_ban', '')}", size=11, color=theme["muted"]),
                            ft.Text(f"Giá niêm yết: {format_money(xe.get('gia_niem_yet', 0))}", size=11, color=theme["text"]),
                        ], spacing=3),
                        padding=ft.Padding(10),
                        bgcolor=theme["surface"],
                        border_radius=10,
                        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
                    )
                )
            compare_panel.content = ft.Column([
                ft.Text("🧭 So sánh nhanh", size=12, color=theme["muted"]),
                ft.Row([
                    ft.Container(
                        content=ft.Text(f"{len(compare_list)} xe đã chọn", color=theme["text"], weight=ft.FontWeight.BOLD, size=12),
                        padding=ft.Padding(left=10, top=6, right=10, bottom=6),
                        bgcolor=theme["surface_alt"],
                        border_radius=10,
                    ),
                    ft.TextButton("BỎ CHỌN", on_click=clear_compare, style=ft.ButtonStyle(color=theme["accent"])),
                    ft.Container(
                        content=ft.Text("XEM SO SÁNH ĐẦY ĐỦ", size=11, weight=ft.FontWeight.BOLD, color=theme["accent_text"]),
                        bgcolor=theme["accent"], padding=ft.Padding(left=10, top=6, right=10, bottom=6), border_radius=8,
                        on_click=mo_dialog_so_sanh, ink=True,
                    ),
                ], spacing=10),
                ft.Column(compare_items, spacing=6),
            ], spacing=6)
        else:
            compare_panel.content = ft.Text("Chọn tối đa 3 xe để so sánh", color=theme["muted"], size=12)
        compare_panel.bgcolor = theme["surface_alt"]
        compare_panel.border = ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"]))
        compare_panel.border_radius = 12
        compare_panel.padding = ft.Padding(12)
        try:
            page.update()
        except Exception:
            pass

    # ================= 3. THÀNH PHẦN GIAO DIỆN USER AN TOÀN =================
    email_hien_thi = user_info.get("email", "Chưa xác định") if user_info and isinstance(user_info, dict) else "nguoidung@demo.com"
    vai_tro_hien_thi = user_info.get("vai_tro", "Người dùng") if user_info and isinstance(user_info, dict) else "Khách"

    giao_dien_user = ft.Container(
        content=ft.Column([
            ft.Container(
                content=ft.Column([
                    ft.CircleAvatar(radius=52, content=ft.Icon(ft.Icons.PERSON, size=50), bgcolor=theme["surface_alt"], color=theme["accent"]),
                    ft.Container(height=10),
                    ft.Text(email_hien_thi, size=22, weight=ft.FontWeight.BOLD, color=theme["text"]),
                    ft.Container(
                        content=ft.Text(f"Vai trò: {vai_tro_hien_thi.upper()}", color="white", size=12, weight=ft.FontWeight.BOLD),
                        bgcolor="#4CAF50" if vai_tro_hien_thi.lower() == "admin" else "#2196F3",
                        padding=ft.Padding(left=10, top=4, right=10, bottom=4),
                        border_radius=15,
                    ),
                    ft.Divider(color="#2D2D35", height=24),
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Tài khoản của bạn", size=14, weight=ft.FontWeight.BOLD, color=theme["text"]),
                            ft.Text("Đã kết nối với showroom Trituent", size=12, color=theme["muted"]),
                        ], spacing=4),
                        bgcolor=theme["surface_alt"],
                        padding=ft.Padding(16),
                        border_radius=12,
                        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
                    ),
                    ft.Container(height=8),
                    ft.Container(
                        content=ft.Row([
                            ft.Icon(ft.Icons.LOGOUT, color="white", size=16),
                            ft.Text("Đăng xuất khỏi thiết bị", color="white", weight=ft.FontWeight.BOLD)
                        ], alignment=ft.MainAxisAlignment.CENTER, spacing=10),
                        bgcolor="#E63946",
                        padding=12,
                        border_radius=8,
                        width=260,
                        alignment=ft.Alignment.CENTER,
                        on_click=lambda e: on_logout() if on_logout else None,
                        ink=True,
                    )
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor="#1F1F24",
                padding=ft.Padding(left=40, top=40, right=40, bottom=40),
                border_radius=15,
                border=ft.Border(top=ft.BorderSide(1, "#2D2D35"), bottom=ft.BorderSide(1, "#2D2D35"), left=ft.BorderSide(1, "#2D2D35"), right=ft.BorderSide(1, "#2D2D35")),
                alignment=ft.Alignment.CENTER,
                width=500,
            )
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        padding=ft.Padding(left=0, top=30, right=0, bottom=0),
        alignment=ft.Alignment.TOP_CENTER,
    )

    # ================= 3a. TIỆN ÍCH: LÁI THỬ / ĐẶT CỌC / TRẢ GÓP / BẢO DƯỠNG / SHOWROOM / SO SÁNH / FAQ =================
    danh_sach_ten_xe = sorted(list(set(str(xe.get("ten_xe", "")) for xe in danh_sach_xe_goc)))

    danh_sach_showroom = [
        {"tinh": "Hà Nội", "ten": "Showroom Trituent Auto Long Biên", "dia_chi": "Số 12 Nguyễn Văn Cừ, Long Biên, Hà Nội", "hotline": "024 3838 1122"},
        {"tinh": "TP.HCM", "ten": "Showroom Trituent Auto Quận 7", "dia_chi": "88 Nguyễn Thị Thập, Quận 7, TP.HCM", "hotline": "028 3773 4455"},
        {"tinh": "Đà Nẵng", "ten": "Showroom Trituent Auto Hải Châu", "dia_chi": "45 Nguyễn Văn Linh, Hải Châu, Đà Nẵng", "hotline": "0236 3567 890"},
        {"tinh": "Hải Phòng", "ten": "Showroom Trituent Auto Hồng Bàng", "dia_chi": "20 Lạch Tray, Hồng Bàng, Hải Phòng", "hotline": "0225 3456 789"},
        {"tinh": "Cần Thơ", "ten": "Showroom Trituent Auto Ninh Kiều", "dia_chi": "10 Nguyễn Văn Cừ, Ninh Kiều, Cần Thơ", "hotline": "0292 3456 789"},
    ]

    danh_sach_faq = [
        {"cau": "Tôi có thể đặt cọc xe trực tuyến không?", "tra_loi": "Có. Bạn chọn xe, bấm ĐẶT CỌC NGAY hoặc MUA NGAY, điền thông tin liên hệ, nhân viên showroom sẽ gọi xác nhận trong 24h."},
        {"cau": "Giá lăn bánh được tính như thế nào?", "tra_loi": "Giá lăn bánh = giá niêm yết + thuế trước bạ theo tỉnh/thành + phí biển số + phí bảo hiểm bắt buộc, hiển thị ngay trên từng mẫu xe."},
        {"cau": "Tôi có thể mua trả góp không?", "tra_loi": "Có. Dùng công cụ Dự toán vay trả góp để ước tính khoản trả hàng tháng theo số tiền trả trước và lãi suất mong muốn."},
        {"cau": "Showroom có hỗ trợ lái thử trước khi mua không?", "tra_loi": "Có. Đăng ký lái thử miễn phí qua nút ĐĂNG KÝ LÁI THỬ, chọn mẫu xe và thời gian phù hợp."},
        {"cau": "Chính sách bảo hành áp dụng bao lâu?", "tra_loi": "Tùy hãng và mẫu xe, thường từ 3-10 năm hoặc theo số km tùy điều kiện đến trước, chi tiết được tư vấn khi mua xe."},
    ]

    def dong_dialog(e=None):
        try:
            page.pop_dialog()
        except Exception:
            pass

    def thong_bao_nhanh(noi_dung, mau="#4CAF50"):
        snack = ft.SnackBar(content=ft.Text(noi_dung, color="white"), bgcolor=mau)
        try:
            page.show_dialog(snack)
        except Exception:
            pass

    # ---------- Dialog: Đăng ký lái thử ----------
    def mo_dialog_lai_thu(hang_goi_y=None):
        ten_input = ft.TextField(label="Họ và tên", bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        sdt_input = ft.TextField(label="Số điện thoại", bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        gia_tri_xe_mac_dinh = None
        if hang_goi_y:
            for ten in danh_sach_ten_xe:
                for xe in danh_sach_xe_goc:
                    if xe.get("ten_xe") == ten and xe.get("hang_xe") == hang_goi_y:
                        gia_tri_xe_mac_dinh = ten
                        break
                if gia_tri_xe_mac_dinh:
                    break
        xe_dropdown = ft.Dropdown(
            label="Mẫu xe muốn lái thử",
            value=gia_tri_xe_mac_dinh,
            bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"],
            options=[ft.dropdown.Option(ten) for ten in danh_sach_ten_xe],
        )
        ngay_input = ft.TextField(label="Ngày mong muốn (vd: 25/07/2026)", bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        loi_text = ft.Text("", size=12, color="#E63946")

        def gui_dang_ky(e):
            if not (ten_input.value or "").strip() or not (sdt_input.value or "").strip() or not xe_dropdown.value:
                loi_text.value = "⚠️ Vui lòng nhập đầy đủ họ tên, số điện thoại và chọn mẫu xe."
                try:
                    loi_text.update()
                except Exception:
                    pass
                return
            dong_dialog()
            thong_bao_nhanh(f"✅ Đã ghi nhận đăng ký lái thử {xe_dropdown.value} cho {ten_input.value}. Showroom sẽ liên hệ tại {sdt_input.value}!")

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("🚗 Đăng ký lái thử", weight=ft.FontWeight.BOLD, color=theme["text"]),
            bgcolor=theme["surface"],
            content=ft.Column([ten_input, sdt_input, xe_dropdown, ngay_input, loi_text], spacing=12, tight=True, width=380),
            actions=[
                ft.TextButton("Huỷ", on_click=dong_dialog, style=ft.ButtonStyle(color=theme["muted"])),
                ft.Container(content=ft.Text("GỬI ĐĂNG KÝ", color=theme["accent_text"], weight=ft.FontWeight.BOLD), bgcolor=theme["accent"], padding=ft.Padding(left=16, top=10, right=16, bottom=10), border_radius=8, on_click=gui_dang_ky, ink=True),
            ],
        )
        page.show_dialog(dialog)

    # ---------- Dialog: Đặt cọc xe ----------
    def mo_dialog_dat_coc(e=None, xe_mac_dinh=None):
        ten_input = ft.TextField(label="Họ và tên", bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        sdt_input = ft.TextField(label="Số điện thoại", bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        xe_dropdown = ft.Dropdown(
            label="Mẫu xe muốn đặt cọc",
            value=xe_mac_dinh.get("ten_xe") if isinstance(xe_mac_dinh, dict) else None,
            bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"],
            options=[ft.dropdown.Option(ten) for ten in danh_sach_ten_xe],
        )
        loi_text = ft.Text("", size=12, color="#E63946")

        def gui_dat_coc(e):
            if not (ten_input.value or "").strip() or not (sdt_input.value or "").strip() or not xe_dropdown.value:
                loi_text.value = "⚠️ Vui lòng nhập đầy đủ thông tin trước khi đặt cọc."
                try:
                    loi_text.update()
                except Exception:
                    pass
                return
            dong_dialog()
            thong_bao_nhanh(f"🎉 Đặt cọc {xe_dropdown.value} thành công! Nhân viên tư vấn sẽ gọi {sdt_input.value} để hoàn tất hồ sơ.")

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("🔒 Đặt cọc xe", weight=ft.FontWeight.BOLD, color=theme["text"]),
            bgcolor=theme["surface"],
            content=ft.Column([
                ft.Text("Đặt cọc giữ ưu đãi hôm nay, hoàn tiền 100% nếu đổi ý trong 7 ngày.", size=12, color=theme["muted"]),
                ten_input, sdt_input, xe_dropdown, loi_text,
            ], spacing=12, tight=True, width=380),
            actions=[
                ft.TextButton("Huỷ", on_click=dong_dialog, style=ft.ButtonStyle(color=theme["muted"])),
                ft.Container(content=ft.Text("XÁC NHẬN ĐẶT CỌC", color=theme["accent_text"], weight=ft.FontWeight.BOLD), bgcolor=theme["accent"], padding=ft.Padding(left=16, top=10, right=16, bottom=10), border_radius=8, on_click=gui_dat_coc, ink=True),
            ],
        )
        page.show_dialog(dialog)

    # ---------- Dialog: Đặt lịch bảo dưỡng ----------
    def mo_dialog_bao_duong(e=None):
        ten_input = ft.TextField(label="Họ và tên", bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        sdt_input = ft.TextField(label="Số điện thoại", bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        bien_so_input = ft.TextField(label="Biển số xe", bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        dich_vu_dropdown = ft.Dropdown(
            label="Loại dịch vụ",
            value="Bảo dưỡng định kỳ",
            bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"],
            options=[ft.dropdown.Option(x) for x in ["Bảo dưỡng định kỳ", "Sửa chữa", "Kiểm tra pin/ắc quy", "Cứu hộ"]],
        )
        ngay_input = ft.TextField(label="Ngày mong muốn (vd: 25/07/2026)", bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        loi_text = ft.Text("", size=12, color="#E63946")

        def gui_dat_lich(e):
            if not (ten_input.value or "").strip() or not (sdt_input.value or "").strip():
                loi_text.value = "⚠️ Vui lòng nhập họ tên và số điện thoại."
                try:
                    loi_text.update()
                except Exception:
                    pass
                return
            dong_dialog()
            thong_bao_nhanh(f"🔧 Đã đặt lịch '{dich_vu_dropdown.value}' cho {ten_input.value}. Showroom sẽ xác nhận qua {sdt_input.value}.")

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("🔧 Đặt lịch bảo dưỡng", weight=ft.FontWeight.BOLD, color=theme["text"]),
            bgcolor=theme["surface"],
            content=ft.Column([ten_input, sdt_input, bien_so_input, dich_vu_dropdown, ngay_input, loi_text], spacing=12, tight=True, width=380),
            actions=[
                ft.TextButton("Huỷ", on_click=dong_dialog, style=ft.ButtonStyle(color=theme["muted"])),
                ft.Container(content=ft.Text("ĐẶT LỊCH", color=theme["accent_text"], weight=ft.FontWeight.BOLD), bgcolor=theme["accent"], padding=ft.Padding(left=16, top=10, right=16, bottom=10), border_radius=8, on_click=gui_dat_lich, ink=True),
            ],
        )
        page.show_dialog(dialog)

    # ---------- Dialog: Dự toán vay trả góp ----------
    def mo_dialog_tra_gop(e=None):
        gia_xe_input = ft.TextField(label="Giá xe (VNĐ)", value="700000000", keyboard_type=ft.KeyboardType.NUMBER, bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        tra_truoc_input = ft.TextField(label="Trả trước (%)", value="30", keyboard_type=ft.KeyboardType.NUMBER, bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        lai_suat_input = ft.TextField(label="Lãi suất (%/năm)", value="8", keyboard_type=ft.KeyboardType.NUMBER, bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"], border_radius=10)
        ky_han_dropdown = ft.Dropdown(
            label="Kỳ hạn vay (tháng)", value="48",
            bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"],
            options=[ft.dropdown.Option(x) for x in ["12", "24", "36", "48", "60", "72"]],
        )
        ket_qua_text = ft.Column([], spacing=4)

        def tinh_tra_gop(e):
            try:
                gia_xe = float(str(gia_xe_input.value).replace(",", "").strip() or 0)
                ty_le_truoc = float(str(tra_truoc_input.value).replace(",", "").strip() or 0) / 100
                lai_suat_nam = float(str(lai_suat_input.value).replace(",", "").strip() or 0) / 100
                so_thang = int(ky_han_dropdown.value or 48)

                so_tien_tra_truoc = gia_xe * ty_le_truoc
                so_tien_vay = gia_xe - so_tien_tra_truoc
                lai_suat_thang = lai_suat_nam / 12

                if lai_suat_thang > 0 and so_thang > 0:
                    tra_gop_hang_thang = so_tien_vay * (lai_suat_thang * (1 + lai_suat_thang) ** so_thang) / (((1 + lai_suat_thang) ** so_thang) - 1)
                elif so_thang > 0:
                    tra_gop_hang_thang = so_tien_vay / so_thang
                else:
                    tra_gop_hang_thang = 0

                tong_thanh_toan = tra_gop_hang_thang * so_thang
                tong_lai = tong_thanh_toan - so_tien_vay

                ket_qua_text.controls = [
                    ft.Divider(color=theme["border"], height=16),
                    ft.Row([ft.Text("Số tiền trả trước:", size=12, color=theme["muted"]), ft.Text(format_money(so_tien_tra_truoc), size=13, color=theme["text"])], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Row([ft.Text("Số tiền cần vay:", size=12, color=theme["muted"]), ft.Text(format_money(so_tien_vay), size=13, color=theme["text"])], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Row([ft.Text("Trả góp hàng tháng:", size=13, weight=ft.FontWeight.BOLD, color=theme["accent"]), ft.Text(format_money(tra_gop_hang_thang), size=16, weight=ft.FontWeight.BOLD, color=theme["accent"])], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Row([ft.Text("Tổng lãi phải trả:", size=12, color=theme["muted"]), ft.Text(format_money(tong_lai), size=13, color=theme["text"])], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ]
            except Exception:
                ket_qua_text.controls = [ft.Text("⚠️ Vui lòng nhập số hợp lệ.", size=12, color="#E63946")]
            try:
                ket_qua_text.update()
            except Exception:
                pass

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("💰 Dự toán vay trả góp", weight=ft.FontWeight.BOLD, color=theme["text"]),
            bgcolor=theme["surface"],
            content=ft.Column([
                gia_xe_input, tra_truoc_input, lai_suat_input, ky_han_dropdown,
                ft.Container(content=ft.Text("TÍNH TOÁN", color=theme["accent_text"], weight=ft.FontWeight.BOLD), bgcolor=theme["accent"], padding=ft.Padding(left=16, top=10, right=16, bottom=10), border_radius=8, on_click=tinh_tra_gop, ink=True, alignment=ft.Alignment.CENTER),
                ket_qua_text,
            ], spacing=12, tight=True, width=380, scroll=ft.ScrollMode.AUTO),
            actions=[ft.TextButton("Đóng", on_click=dong_dialog, style=ft.ButtonStyle(color=theme["muted"]))],
        )
        page.show_dialog(dialog)

    # ---------- Dialog: Dự toán chi phí lăn bánh ----------
    def mo_dialog_chi_phi_lan_banh(e=None):
        xe_dropdown = ft.Dropdown(
            label="Chọn mẫu xe",
            bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"],
            options=[ft.dropdown.Option(ten) for ten in danh_sach_ten_xe],
        )
        tinh_dropdown = ft.Dropdown(
            label="Tỉnh/thành đăng ký",
            value=tinh_thanh_chon,
            bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"], focused_border_color=theme["accent"],
            options=[ft.dropdown.Option(x) for x in danh_sach_tinh_thanh],
        )
        ket_qua_text = ft.Column([], spacing=4)

        def tinh_chi_phi(e):
            xe_chon = next((x for x in danh_sach_xe_goc if x.get("ten_xe") == xe_dropdown.value), None)
            if not xe_chon:
                ket_qua_text.controls = [ft.Text("⚠️ Vui lòng chọn một mẫu xe.", size=12, color="#E63946")]
                try:
                    ket_qua_text.update()
                except Exception:
                    pass
                return
            gia_ny = xe_chon.get("gia_niem_yet", 0)
            tinh_thanh_du_toan = tinh_dropdown.value or "Hà Nội"
            try:
                base = int(float(str(gia_ny).replace(",", "").strip()))
            except Exception:
                base = 0
            ty_le_thue = 0.12 if tinh_thanh_du_toan in ["Hà Nội", "TP.HCM"] else 0.10
            phi_bien = 20000000 if tinh_thanh_du_toan in ["Hà Nội", "TP.HCM"] else 1000000
            thue_truoc_ba = int(base * ty_le_thue)
            phi_bao_hiem = 90000
            tong_lan_banh = base + thue_truoc_ba + phi_bien + phi_bao_hiem
            ket_qua_text.controls = [
                ft.Divider(color=theme["border"], height=16),
                ft.Row([ft.Text("Giá niêm yết:", size=12, color=theme["muted"]), ft.Text(format_money(base), size=13, color=theme["text"])], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row([ft.Text("Thuế trước bạ:", size=12, color=theme["muted"]), ft.Text(format_money(thue_truoc_ba), size=13, color=theme["text"])], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row([ft.Text("Phí biển số:", size=12, color=theme["muted"]), ft.Text(format_money(phi_bien), size=13, color=theme["text"])], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row([ft.Text("Bảo hiểm bắt buộc:", size=12, color=theme["muted"]), ft.Text(format_money(phi_bao_hiem), size=13, color=theme["text"])], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row([ft.Text("Tổng chi phí lăn bánh:", size=13, weight=ft.FontWeight.BOLD, color=theme["accent"]), ft.Text(format_money(tong_lan_banh), size=16, weight=ft.FontWeight.BOLD, color=theme["accent"])], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ]
            try:
                ket_qua_text.update()
            except Exception:
                pass

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("🧮 Dự toán chi phí lăn bánh", weight=ft.FontWeight.BOLD, color=theme["text"]),
            bgcolor=theme["surface"],
            content=ft.Column([
                ft.Text("Ước tính nhanh chi phí lăn bánh gồm giá xe, thuế trước bạ, biển số và bảo hiểm.", size=12, color=theme["muted"]),
                xe_dropdown, tinh_dropdown,
                ft.Container(content=ft.Text("TÍNH NGAY", color=theme["accent_text"], weight=ft.FontWeight.BOLD), bgcolor=theme["accent"], padding=ft.Padding(left=16, top=10, right=16, bottom=10), border_radius=8, on_click=tinh_chi_phi, ink=True, alignment=ft.Alignment.CENTER),
                ket_qua_text,
            ], spacing=12, tight=True, width=380, scroll=ft.ScrollMode.AUTO),
            actions=[ft.TextButton("Đóng", on_click=dong_dialog, style=ft.ButtonStyle(color=theme["muted"]))],
        )
        page.show_dialog(dialog)

    # ---------- Dialog: Tìm showroom ----------
    def mo_dialog_showroom(e=None):
        ket_qua = [sr for sr in danh_sach_showroom if sr["tinh"] == tinh_thanh_chon]
        if not ket_qua:
            ket_qua = danh_sach_showroom
        the_showroom = []
        for sr in ket_qua:
            the_showroom.append(
                ft.Container(
                    content=ft.Column([
                        ft.Text(sr["ten"], size=13, weight=ft.FontWeight.BOLD, color=theme["text"]),
                        ft.Row([ft.Icon(ft.Icons.LOCATION_ON_ROUNDED, size=13, color=theme["accent"]), ft.Text(sr["dia_chi"], size=11, color=theme["muted"])], spacing=6),
                        ft.Row([ft.Icon(ft.Icons.PHONE_ROUNDED, size=13, color=theme["accent"]), ft.Text(sr["hotline"], size=11, color=theme["muted"])], spacing=6),
                    ], spacing=4),
                    bgcolor=theme["surface_alt"], padding=ft.Padding(left=12, top=12, right=12, bottom=12), border_radius=10,
                )
            )
        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text(f"📍 Showroom tại {tinh_thanh_chon}", weight=ft.FontWeight.BOLD, color=theme["text"]),
            bgcolor=theme["surface"],
            content=ft.Column(the_showroom, spacing=10, tight=True, width=380, scroll=ft.ScrollMode.AUTO),
            actions=[ft.TextButton("Đóng", on_click=dong_dialog, style=ft.ButtonStyle(color=theme["muted"]))],
        )
        page.show_dialog(dialog)

    # ---------- Dialog: So sánh chi tiết ----------
    def mo_dialog_so_sanh(e=None):
        if not compare_list:
            thong_bao_nhanh("⚠️ Hãy chọn ít nhất 1 xe để so sánh.", mau="#E63946")
            return
        hang_bang = []
        for xe in compare_list:
            gia_ny = xe.get("gia_niem_yet", 0)
            gia_lb = tinh_nhanh_lan_banh(gia_ny, tinh_thanh_chon)
            hang_bang.append(
                ft.Container(
                    content=ft.Column([
                        ft.Image(src=xe.get("hinh_anh", ""), height=100, fit=ft.BoxFit.COVER, border_radius=10),
                        ft.Text(xe.get("ten_xe", ""), size=14, weight=ft.FontWeight.BOLD, color=theme["text"]),
                        ft.Text(f"{xe.get('hang_xe','')} • {xe.get('phien_ban','')}", size=11, color=theme["muted"]),
                        ft.Divider(color=theme["border"], height=8),
                        ft.Text(f"Loại xe: {xe.get('loai_xe','')}", size=11, color=theme["muted"]),
                        ft.Text(f"Giá niêm yết: {format_money(gia_ny)}", size=11, color=theme["muted"]),
                        ft.Text(f"Lăn bánh ({tinh_thanh_chon}): {format_money(gia_lb)}", size=12, weight=ft.FontWeight.BOLD, color=theme["accent"]),
                    ], spacing=4),
                    bgcolor=theme["surface_alt"], padding=ft.Padding(left=12, top=12, right=12, bottom=12), border_radius=12, width=180,
                )
            )
        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("⚖️ So sánh chi tiết", weight=ft.FontWeight.BOLD, color=theme["text"]),
            bgcolor=theme["surface"],
            content=ft.Row(hang_bang, spacing=12, scroll=ft.ScrollMode.AUTO, tight=True),
            actions=[ft.TextButton("Đóng", on_click=dong_dialog, style=ft.ButtonStyle(color=theme["muted"]))],
        )
        page.show_dialog(dialog)

    # ---------- FAQ (câu hỏi thường gặp) - hiển thị trực tiếp trên trang ----------
    faq_tiles = [
        ft.ExpansionTile(
            title=ft.Text(item["cau"], size=13, weight=ft.FontWeight.BOLD, color=theme["text"]),
            controls=[ft.Container(content=ft.Text(item["tra_loi"], size=12, color=theme["muted"]), padding=ft.Padding(left=16, top=4, right=16, bottom=12))],
            bgcolor=theme["surface_alt"],
            collapsed_bgcolor=theme["surface_alt"],
        ) for item in danh_sach_faq
    ]

    faq_section = ft.Container(
        content=ft.Column([
        ft.Text("❓ Câu hỏi thường gặp", size=16, weight=ft.FontWeight.BOLD, color=theme["text"]),
        ft.Container(height=8),
        ft.Column(faq_tiles, spacing=8),
        ], spacing=4),
        bgcolor=theme["surface"],
        border_radius=16,
        padding=ft.Padding(18),
        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
    )

    tien_ich_row = ft.Row([
        ft.Container(
            content=ft.Row([ft.Icon(ft.Icons.DIRECTIONS_CAR_ROUNDED, size=14, color=theme["accent"]), ft.Text("Đăng ký lái thử", size=12, weight=ft.FontWeight.BOLD, color=theme["text"])], spacing=6),
            bgcolor=theme["surface_alt"], padding=ft.Padding(left=14, top=10, right=14, bottom=10), border_radius=20,
            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
            on_click=lambda e: mo_dialog_lai_thu(), ink=True,
        ),
        ft.Container(
            content=ft.Row([ft.Icon(ft.Icons.SWAP_HORIZ_ROUNDED, size=14, color=theme["accent"]), ft.Text("So sánh xe", size=12, weight=ft.FontWeight.BOLD, color=theme["text"])], spacing=6),
            bgcolor=theme["surface_alt"], padding=ft.Padding(left=14, top=10, right=14, bottom=10), border_radius=20,
            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
            on_click=mo_dialog_so_sanh, ink=True,
        ),
        ft.Container(
            content=ft.Row([ft.Icon(ft.Icons.CALCULATE_ROUNDED, size=14, color=theme["accent"]), ft.Text("Chi phí lăn bánh", size=12, weight=ft.FontWeight.BOLD, color=theme["text"])], spacing=6),
            bgcolor=theme["surface_alt"], padding=ft.Padding(left=14, top=10, right=14, bottom=10), border_radius=20,
            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
            on_click=mo_dialog_chi_phi_lan_banh, ink=True,
        ),
        ft.Container(
            content=ft.Row([ft.Icon(ft.Icons.PAYMENTS_ROUNDED, size=14, color=theme["accent"]), ft.Text("Dự toán trả góp", size=12, weight=ft.FontWeight.BOLD, color=theme["text"])], spacing=6),
            bgcolor=theme["surface_alt"], padding=ft.Padding(left=14, top=10, right=14, bottom=10), border_radius=20,
            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
            on_click=mo_dialog_tra_gop, ink=True,
        ),
        ft.Container(
            content=ft.Row([ft.Icon(ft.Icons.BUILD_ROUNDED, size=14, color=theme["accent"]), ft.Text("Đặt lịch bảo dưỡng", size=12, weight=ft.FontWeight.BOLD, color=theme["text"])], spacing=6),
            bgcolor=theme["surface_alt"], padding=ft.Padding(left=14, top=10, right=14, bottom=10), border_radius=20,
            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
            on_click=mo_dialog_bao_duong, ink=True,
        ),
        ft.Container(
            content=ft.Row([ft.Icon(ft.Icons.LOCATION_ON_ROUNDED, size=14, color=theme["accent"]), ft.Text("Tìm showroom", size=12, weight=ft.FontWeight.BOLD, color=theme["text"])], spacing=6),
            bgcolor=theme["surface_alt"], padding=ft.Padding(left=14, top=10, right=14, bottom=10), border_radius=20,
            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
            on_click=mo_dialog_showroom, ink=True,
        ),
    ], spacing=10, scroll=ft.ScrollMode.AUTO, wrap=False)

    # ================= 3b. CÁC KHỐI BỔ SUNG: HERO, DỊCH VỤ, ĐĂNG KÝ TIN, FOOTER =================
    newsletter_email_input = ft.TextField(
        hint_text="Nhập email của bạn để nhận ưu đãi...",
        bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"],
        focused_border_color=theme["accent"], border_radius=10, content_padding=14, expand=True,
    )
    newsletter_status_text = ft.Text("", size=12, color=theme["accent"])

    def dang_ky_nhan_tin(e):
        gia_tri = (newsletter_email_input.value or "").strip()
        if "@" in gia_tri and "." in gia_tri:
            newsletter_status_text.value = "✅ Đăng ký nhận thông tin ưu đãi thành công!"
            newsletter_status_text.color = "#4CAF50"
            newsletter_email_input.value = ""
        else:
            newsletter_status_text.value = "⚠️ Vui lòng nhập email hợp lệ."
            newsletter_status_text.color = "#E63946"
        try:
            newsletter_status_text.update()
            newsletter_email_input.update()
        except Exception:
            pass

    # ---------- Banner Slider (Carousel) kiểu trang chủ VinFast ----------
    banner_slides_data = [
        {
            "badge": "MÃNH LIỆT TINH THẦN VIỆT",
            "title": "Ưu đãi lên đến 80 triệu đồng",
            "desc": "Đặt cọc xe điện ngay hôm nay để nhận voucher và quà tặng hấp dẫn từ showroom.",
            "icon": ft.Icons.ELECTRIC_CAR_ROUNDED,
            "btn1": ("ĐẶT CỌC NGAY", ft.Icons.LOCK_CLOCK_ROUNDED, mo_dialog_dat_coc),
            "btn2": ("ĐĂNG KÝ LÁI THỬ", ft.Icons.DIRECTIONS_CAR_ROUNDED, lambda e: mo_dialog_lai_thu()),
        },
        {
            "badge": "ƯU ĐÃI THÁNG NÀY",
            "title": "Giảm ngay 5% + Tặng gói phụ kiện",
            "desc": "Áp dụng cho các mẫu xe nổi bật, số lượng ưu đãi có hạn theo từng showroom.",
            "icon": ft.Icons.CARD_GIFTCARD_ROUNDED,
            "btn1": ("XEM ƯU ĐÃI", ft.Icons.LOCAL_OFFER_ROUNDED, mo_dialog_dat_coc),
            "btn2": ("SO SÁNH XE", ft.Icons.SWAP_HORIZ_ROUNDED, mo_dialog_so_sanh),
        },
        {
            "badge": "TRẢ GÓP LINH HOẠT",
            "title": "Lãi suất ưu đãi, duyệt hồ sơ 24h",
            "desc": "Dự toán nhanh khoản trả góp hàng tháng phù hợp với tài chính của bạn.",
            "icon": ft.Icons.PAYMENTS_ROUNDED,
            "btn1": ("TÍNH TRẢ GÓP", ft.Icons.CALCULATE_ROUNDED, mo_dialog_tra_gop),
            "btn2": ("CHI PHÍ LĂN BÁNH", ft.Icons.RECEIPT_LONG_ROUNDED, mo_dialog_chi_phi_lan_banh),
        },
        {
            "badge": "DỊCH VỤ HẬU MÃI",
            "title": "Bảo dưỡng chính hãng, hỗ trợ 24/7",
            "desc": "Hệ thống showroom và xưởng dịch vụ rộng khắp luôn sẵn sàng đồng hành cùng bạn.",
            "icon": ft.Icons.BUILD_ROUNDED,
            "btn1": ("ĐẶT LỊCH BẢO DƯỠNG", ft.Icons.BUILD_ROUNDED, mo_dialog_bao_duong),
            "btn2": ("TÌM SHOWROOM", ft.Icons.LOCATION_ON_ROUNDED, mo_dialog_showroom),
        },
    ]

    banner_content_area = ft.AnimatedSwitcher(
        content=ft.Container(),
        transition=ft.AnimatedSwitcherTransition.FADE,
        duration=350,
        reverse_duration=200,
    )
    banner_dot_controls = []

    def _tao_slide_banner(idx):
        slide = banner_slides_data[idx]
        ten1, icon1, click1 = slide["btn1"]
        ten2, icon2, click2 = slide["btn2"]
        return ft.Row([
            ft.Column([
                ft.Container(
                    content=ft.Text(slide["badge"], size=11, weight=ft.FontWeight.BOLD, color=theme["accent_text"]),
                    bgcolor=theme["accent"], padding=ft.Padding(left=10, top=4, right=10, bottom=4), border_radius=20,
                ),
                ft.Container(height=8),
                ft.Text(slide["title"], size=26, weight=ft.FontWeight.BOLD, color=theme["text"]),
                ft.Text(slide["desc"], size=13, color=theme["muted"]),
                ft.Container(height=14),
                ft.Row([
                    ft.Container(
                        content=ft.Row([ft.Icon(icon1, color=theme["accent_text"], size=16), ft.Text(ten1, color=theme["accent_text"], weight=ft.FontWeight.BOLD, size=13)], spacing=6),
                        bgcolor=theme["accent"], padding=ft.Padding(left=18, top=12, right=18, bottom=12), border_radius=10, on_click=click1, ink=True,
                    ),
                    ft.Container(
                        content=ft.Row([ft.Icon(icon2, color=theme["text"], size=16), ft.Text(ten2, color=theme["text"], weight=ft.FontWeight.BOLD, size=13)], spacing=6),
                        bgcolor=theme["surface_alt"], padding=ft.Padding(left=18, top=12, right=18, bottom=12), border_radius=10,
                        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
                        on_click=click2, ink=True,
                    ),
                ], spacing=10),
            ], expand=True, spacing=2),
            ft.Container(
                content=ft.Icon(slide["icon"], size=110, color=theme["accent"]),
                width=160, height=160, bgcolor=theme["surface_alt"], border_radius=100, alignment=ft.Alignment.CENTER,
            ),
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    def _cap_nhat_banner():
        banner_content_area.content = _tao_slide_banner(banner_index)
        for i, dot in enumerate(banner_dot_controls):
            dot.bgcolor = theme["accent"] if i == banner_index else theme["border"]
            dot.width = 22 if i == banner_index else 8
        try:
            banner_content_area.update()
            page.update()
        except Exception:
            pass

    def chuyen_banner(buoc):
        nonlocal banner_index
        banner_index = (banner_index + buoc) % len(banner_slides_data)
        _cap_nhat_banner()

    def chon_banner(idx):
        nonlocal banner_index
        banner_index = idx
        _cap_nhat_banner()

    for _i in range(len(banner_slides_data)):
        banner_dot_controls.append(
            ft.Container(
                width=22 if _i == banner_index else 8, height=8, border_radius=4,
                bgcolor=theme["accent"] if _i == banner_index else theme["border"],
                on_click=lambda e, i=_i: chon_banner(i), ink=True, animate=200,
            )
        )
    banner_content_area.content = _tao_slide_banner(banner_index)

    hero_banner = ft.Container(
        content=ft.Column([
            banner_content_area,
            ft.Container(height=10),
            ft.Row([
                ft.Container(content=ft.Icon(ft.Icons.CHEVRON_LEFT_ROUNDED, size=18, color=theme["muted"]), on_click=lambda e: chuyen_banner(-1), ink=True, border_radius=20, padding=4),
                ft.Row(banner_dot_controls, spacing=6),
                ft.Container(content=ft.Icon(ft.Icons.CHEVRON_RIGHT_ROUNDED, size=18, color=theme["muted"]), on_click=lambda e: chuyen_banner(1), ink=True, border_radius=20, padding=4),
            ], alignment=ft.MainAxisAlignment.CENTER, spacing=10),
        ], spacing=0),
        bgcolor=theme["surface"],
        border_radius=18,
        padding=ft.Padding(24),
        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
    )

    def tao_the_dich_vu(icon, tieu_de, mo_ta, on_click=None):
        return ft.Container(
            content=ft.Column([
                ft.Container(content=ft.Icon(icon, color=theme["accent_text"], size=22), bgcolor=theme["accent"], padding=10, border_radius=10),
                ft.Container(height=8),
                ft.Text(tieu_de, size=14, weight=ft.FontWeight.BOLD, color=theme["text"]),
                ft.Text(mo_ta, size=11, color=theme["muted"]),
            ], spacing=4),
            bgcolor=theme["surface_alt"],
            padding=ft.Padding(16),
            border_radius=14,
            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
            col={"sm": 12, "md": 6, "lg": 3},
            on_click=on_click,
            ink=True if on_click else False,
        )

    dich_vu_section = ft.Container(
        content=ft.Column([
            ft.Text("🛠️ Bảo hành & Dịch vụ hậu mãi", size=16, weight=ft.FontWeight.BOLD, color=theme["text"]),
            ft.Text("Hệ thống showroom, đại lý và xưởng dịch vụ rộng khắp, luôn sẵn sàng đồng hành cùng bạn.", size=12, color=theme["muted"]),
            ft.Container(height=10),
            ft.ResponsiveRow([
                tao_the_dich_vu(ft.Icons.VERIFIED_USER_ROUNDED, "Bảo hành chính hãng", "Chính sách bảo hành minh bạch cho mọi dòng xe.", on_click=lambda e: thong_bao_nhanh("📄 Chi tiết chính sách bảo hành sẽ được tư vấn viên gửi qua Zalo/Email.")),
                tao_the_dich_vu(ft.Icons.BUILD_ROUNDED, "Bảo dưỡng định kỳ", "Lịch bảo dưỡng nhắc nhở, đặt lịch nhanh chóng.", on_click=mo_dialog_bao_duong),
                tao_the_dich_vu(ft.Icons.EV_STATION_ROUNDED, "Pin & Trạm sạc", "Mạng lưới trạm sạc phủ khắp, hỗ trợ thuê pin linh hoạt.", on_click=mo_dialog_showroom),
                tao_the_dich_vu(ft.Icons.SUPPORT_AGENT_ROUNDED, "Hỗ trợ 24/7", "Tổng đài tư vấn luôn sẵn sàng giải đáp mọi thắc mắc.", on_click=lambda e: thong_bao_nhanh("📞 Hotline hỗ trợ 24/7: 1900 6363")),
            ], spacing=12),
        ], spacing=4),
        bgcolor=theme["surface"],
        border_radius=16,
        padding=ft.Padding(18),
        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
    )

    newsletter_section = ft.Container(
        content=ft.Column([
            ft.Text("📩 Đăng ký nhận thông tin ưu đãi", size=15, weight=ft.FontWeight.BOLD, color=theme["text"]),
            ft.Text("Nhận sớm nhất thông tin khuyến mãi, ra mắt mẫu xe mới từ showroom.", size=12, color=theme["muted"]),
            ft.Container(height=10),
            ft.Row([
                newsletter_email_input,
                ft.Container(
                    content=ft.Text("ĐĂNG KÝ", color=theme["accent_text"], weight=ft.FontWeight.BOLD, size=13),
                    bgcolor=theme["accent"], padding=ft.Padding(left=18, top=14, right=18, bottom=14), border_radius=10,
                    on_click=dang_ky_nhan_tin, ink=True,
                ),
            ], spacing=10),
            newsletter_status_text,
        ], spacing=4),
        bgcolor=theme["surface_alt"],
        border_radius=16,
        padding=ft.Padding(18),
        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
    )

    def tao_lien_ket_footer(icon):
        return ft.Container(
            content=ft.Icon(icon, size=16, color=theme["text"]),
            width=34, height=34, bgcolor=theme["surface_alt"], border_radius=17, alignment=ft.Alignment.CENTER,
            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
            ink=True,
        )

    def _muc_footer(nhan, on_click=None):
        return ft.Container(
            content=ft.Text(f"• {nhan}", size=12, color=theme["muted"]),
            on_click=on_click, ink=bool(on_click), padding=ft.Padding(top=2, bottom=2, left=0, right=0),
        )

    footer_section = ft.Container(
        content=ft.Column([
            ft.Divider(color=theme["border"], height=1),
            ft.Container(height=14),
            ft.ResponsiveRow([
                ft.Column([
                    ft.Row([
                        ft.Container(content=ft.Icon(ft.Icons.DIRECTIONS_CAR_FILLED_ROUNDED, color=theme["accent_text"], size=18), bgcolor=theme["accent"], padding=8, border_radius=8),
                        ft.Text("TRITUENT AUTO SHOWROOM", size=14, weight=ft.FontWeight.BOLD, color=theme["text"]),
                    ], spacing=8),
                    ft.Container(height=8),
                    ft.Text("Đại lý ô tô đa thương hiệu - Đồng hành cùng bạn trên mọi hành trình.", size=11, color=theme["muted"]),
                    ft.Container(height=8),
                    ft.Row([tao_lien_ket_footer(ft.Icons.FACEBOOK_ROUNDED), tao_lien_ket_footer(ft.Icons.PLAY_CIRCLE_ROUNDED), tao_lien_ket_footer(ft.Icons.ALTERNATE_EMAIL_ROUNDED)], spacing=8),
                ], col={"sm": 12, "md": 4, "lg": 3}, spacing=2),
                ft.Column([
                    ft.Text("Liên hệ", size=13, weight=ft.FontWeight.BOLD, color=theme["text"]),
                    ft.Row([ft.Icon(ft.Icons.PHONE_IN_TALK_ROUNDED, size=14, color=theme["accent"]), ft.Text("1900 6363", size=12, color=theme["muted"])], spacing=6),
                    ft.Row([ft.Icon(ft.Icons.EMAIL_ROUNDED, size=14, color=theme["accent"]), ft.Text("hotro@trituentauto.vn", size=12, color=theme["muted"])], spacing=6),
                    ft.Row([ft.Icon(ft.Icons.LOCATION_ON_ROUNDED, size=14, color=theme["accent"]), ft.Text("Hà Nội • TP.HCM • Đà Nẵng", size=12, color=theme["muted"])], spacing=6),
                ], col={"sm": 12, "md": 4, "lg": 3}, spacing=8),
                ft.Column([
                    ft.Text("Tiện ích", size=13, weight=ft.FontWeight.BOLD, color=theme["text"]),
                    _muc_footer("Đăng ký lái thử", on_click=lambda e: mo_dialog_lai_thu()),
                    _muc_footer("So sánh xe", on_click=mo_dialog_so_sanh),
                    _muc_footer("Dự toán chi phí lăn bánh", on_click=mo_dialog_chi_phi_lan_banh),
                    _muc_footer("Dự toán vay trả góp", on_click=mo_dialog_tra_gop),
                    _muc_footer("Đặt lịch bảo dưỡng", on_click=mo_dialog_bao_duong),
                    _muc_footer("Tìm showroom & trạm sạc", on_click=mo_dialog_showroom),
                ], col={"sm": 12, "md": 6, "lg": 3}, spacing=4),
                ft.Column([
                    ft.Text("Hỗ trợ", size=13, weight=ft.FontWeight.BOLD, color=theme["text"]),
                    _muc_footer("Câu hỏi thường gặp", on_click=lambda e: thong_bao_nhanh("❓ Xem mục Câu hỏi thường gặp ở cuối trang showroom.")),
                    _muc_footer("Tra cứu tình trạng xe", on_click=lambda e: thong_bao_nhanh("🔍 Liên hệ hotline 1900 6363 kèm biển số để tra cứu.")),
                    ft.Container(height=6),
                    ft.Text("Thảo luận", size=13, weight=ft.FontWeight.BOLD, color=theme["text"]),
                    _muc_footer("Cộng đồng người dùng showroom", on_click=lambda e: thong_bao_nhanh("💬 Cộng đồng khách hàng sẽ sớm ra mắt.")),
                ], col={"sm": 12, "md": 6, "lg": 3}, spacing=4),
            ], spacing=16),
            ft.Container(height=14),
            ft.Divider(color=theme["border"], height=1),
            ft.Container(height=10),
            ft.Text("© 2026 Trituent Auto Showroom. Mọi thông tin giá bán chỉ mang tính chất tham khảo.", size=11, color=theme["muted"]),
        ], spacing=4),
        padding=ft.Padding(top=10, bottom=20, left=0, right=0),
    )

    giao_dien_showroom = ft.Column([
        hero_banner,
        ft.Container(height=10),
        tien_ich_row,
        ft.Container(height=8),
        ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Column([
                        ft.Text("TRITUENT AUTO SHOWROOM", size=20, weight=ft.FontWeight.BOLD, color=theme["text"]),
                        ft.Text("Chọn xe ưng ý, nhận báo giá lăn bánh và ưu đãi ngay hôm nay", size=13, color=theme["muted"]),
                    ], spacing=4),
                    ft.Container(
                        content=ft.Row([
                            ft.Icon(ft.Icons.LOCAL_OFFER_ROUNDED, color=theme["accent"], size=18),
                            ft.Text("Đang khuyến mãi tháng này", color=theme["text"], weight=ft.FontWeight.BOLD, size=12),
                        ], spacing=6),
                        bgcolor=theme["surface_alt"],
                        padding=ft.Padding(left=12, top=8, right=12, bottom=8),
                        border_radius=20,
                        border=ft.Border(top=ft.BorderSide(1, theme["accent"]), bottom=ft.BorderSide(1, theme["accent"]), left=ft.BorderSide(1, theme["accent"]), right=ft.BorderSide(1, theme["accent"])),
                    )
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Container(height=12),
                ft.Row([
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Tổng xe", size=11, color=theme["muted"]),
                            ft.Text(str(len(danh_sach_xe_goc)), size=22, weight=ft.FontWeight.BOLD, color=theme["text"])
                        ], spacing=2),
                        bgcolor=theme["surface_alt"],
                        padding=ft.Padding(14),
                        border_radius=12,
                        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
                        expand=True,
                    ),
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Tỉnh đã chọn", size=11, color=theme["muted"]),
                            ft.Text(tinh_thanh_chon, size=18, weight=ft.FontWeight.BOLD, color=theme["accent"])
                        ], spacing=2),
                        bgcolor=theme["surface_alt"],
                        padding=ft.Padding(14),
                        border_radius=12,
                        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
                        expand=True,
                    ),
                ], spacing=12),
            ], spacing=6),
            bgcolor=theme["surface"],
            border_radius=16,
            padding=ft.Padding(16),
            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
        ),
        ft.Container(height=8),
        ft.Row([search_input, dropdown_tinh_thanh], spacing=15, alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Container(
            content=ft.Column([
                ft.Text("🏷️ Danh sách hãng xe", size=12, color=theme["muted"]),
                ft.Container(content=brand_tabs_row, margin=ft.Margin(0, 0, 0, 0)),
            ], spacing=8),
            bgcolor=theme["surface_alt"],
            border_radius=12,
            padding=ft.Padding(12),
            border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
        ),
        ft.Container(height=12),
        brand_info_panel,
        ft.Container(height=4),
        compare_panel,
        row_loai_xe,
        status_indicator,
        ft.Column([grid_danh_sach_xe], spacing=10),
        ft.Container(height=8),
        dich_vu_section,
        ft.Container(height=8),
        faq_section,
        ft.Container(height=8),
        newsletter_section,
        footer_section,
    ], spacing=15)

    # ================= 4. KHỞI TẠO TIÊU ĐỀ CHÍNH VÀ RENDER MÀN HÌNH =================
    theme_toggle = ft.Container(
        content=ft.Row([
            ft.Icon(ft.Icons.BRIGHTNESS_4_ROUNDED, color=theme["accent"], size=16),
            ft.Text("Light/Dark", color=theme["text"], size=12, weight=ft.FontWeight.BOLD),
        ], spacing=6),
        padding=ft.Padding(left=12, top=8, right=12, bottom=8),
        bgcolor=theme["surface_alt"],
        border_radius=20,
        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
        on_click=toggle_theme,
        ink=True,
    )

    hotline_chip = ft.Container(
        content=ft.Row([
            ft.Icon(ft.Icons.PHONE_IN_TALK_ROUNDED, color=theme["accent"], size=16),
            ft.Text("Hotline tư vấn mua xe: 1900 6363", color=theme["text"], size=12, weight=ft.FontWeight.BOLD),
        ], spacing=6),
        padding=ft.Padding(left=12, top=8, right=12, bottom=8),
        bgcolor=theme["surface_alt"],
        border_radius=20,
        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
    )

    dang_ky_lai_thu_btn = ft.Container(
        content=ft.Row([
            ft.Icon(ft.Icons.DIRECTIONS_CAR_ROUNDED, color=theme["accent_text"], size=15),
            ft.Text("ĐĂNG KÝ LÁI THỬ", color=theme["accent_text"], weight=ft.FontWeight.BOLD, size=12),
        ], spacing=6),
        bgcolor=theme["accent"], padding=ft.Padding(left=14, top=9, right=14, bottom=9), border_radius=20,
        on_click=lambda e: mo_dialog_lai_thu(), ink=True,
    )

    tai_khoan_chip = ft.Container(
        content=ft.Row([
            ft.Icon(ft.Icons.ACCOUNT_CIRCLE_ROUNDED, color=theme["accent"], size=18),
            ft.Text(email_hien_thi if user_info else "Đăng nhập / Đăng ký", color=theme["text"], size=12, weight=ft.FontWeight.BOLD),
        ], spacing=6),
        padding=ft.Padding(left=12, top=8, right=12, bottom=8),
        bgcolor=theme["surface_alt"], border_radius=20,
        border=ft.Border(top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]), left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"])),
        on_click=lambda e: chuyen_tab("user"), ink=True,
    )

    def _muc_menu(nhan, icon, on_click):
        return ft.PopupMenuItem(content=ft.Text(nhan, size=12), icon=icon, on_click=on_click)

    menu_o_to = ft.PopupMenuButton(
        content=ft.Row([ft.Text("Ô tô", color=theme["text"], weight=ft.FontWeight.BOLD, size=13), ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN_ROUNDED, size=16, color=theme["muted"])], spacing=2),
        items=[
            _muc_menu("Động cơ điện (VinFast, Hyundai Ioniq...)", ft.Icons.ELECTRIC_CAR_ROUNDED, lambda e: chon_loai_xe("Xe Điện")),
            _muc_menu("Động cơ xăng", ft.Icons.LOCAL_GAS_STATION_ROUNDED, lambda e: chon_loai_xe("Xe Xăng")),
            _muc_menu("Xem tất cả mẫu xe", ft.Icons.APPS_ROUNDED, lambda e: chon_hang_xe("Tất cả")),
        ],
    )
    menu_hau_mai = ft.PopupMenuButton(
        content=ft.Row([ft.Text("Dịch vụ hậu mãi", color=theme["text"], weight=ft.FontWeight.BOLD, size=13), ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN_ROUNDED, size=16, color=theme["muted"])], spacing=2),
        items=[
            _muc_menu("Đặt lịch bảo dưỡng", ft.Icons.BUILD_ROUNDED, mo_dialog_bao_duong),
            _muc_menu("Thông tin bảo hành", ft.Icons.VERIFIED_USER_ROUNDED, lambda e: thong_bao_nhanh("📄 Chi tiết chính sách bảo hành sẽ được tư vấn viên gửi qua Zalo/Email.")),
            _muc_menu("Tra cứu tình trạng xe", ft.Icons.FIND_IN_PAGE_ROUNDED, lambda e: thong_bao_nhanh("🔍 Vui lòng liên hệ hotline 1900 6363 kèm biển số để tra cứu.")),
        ],
    )
    menu_pin_sac = ft.PopupMenuButton(
        content=ft.Row([ft.Text("Pin và trạm sạc", color=theme["text"], weight=ft.FontWeight.BOLD, size=13), ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN_ROUNDED, size=16, color=theme["muted"])], spacing=2),
        items=[
            _muc_menu("Tìm trạm sạc gần bạn", ft.Icons.EV_STATION_ROUNDED, mo_dialog_showroom),
            _muc_menu("Chính sách thuê pin", ft.Icons.BATTERY_CHARGING_FULL_ROUNDED, lambda e: thong_bao_nhanh("🔋 Chính sách thuê pin linh hoạt, chi tiết liên hệ showroom.")),
        ],
    )

    nav_menu_row = ft.Row([
        ft.TextButton(content=ft.Text("Giới thiệu", color=theme["text"], weight=ft.FontWeight.BOLD, size=13), on_click=lambda e: thong_bao_nhanh("🏢 Trituent Auto Showroom - Đại lý ô tô chính hãng đa thương hiệu.")),
        menu_o_to,
        ft.TextButton(content=ft.Text("Xe máy điện", color=theme["text"], weight=ft.FontWeight.BOLD, size=13), on_click=lambda e: thong_bao_nhanh("🛵 Danh mục xe máy điện sẽ sớm ra mắt tại showroom.")),
        ft.TextButton(content=ft.Text("Phụ kiện xe", color=theme["text"], weight=ft.FontWeight.BOLD, size=13), on_click=lambda e: thong_bao_nhanh("🛠️ Phụ kiện chính hãng có sẵn tại showroom, liên hệ để đặt mua.")),
        menu_hau_mai,
        menu_pin_sac,
    ], spacing=4, scroll=ft.ScrollMode.AUTO, wrap=False)

    header = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Row([
                    ft.Container(content=ft.Icon(ft.Icons.DIRECTIONS_CAR_FILLED_ROUNDED, color=theme["accent_text"], size=26), bgcolor=theme["accent"], padding=ft.Padding(left=8, top=8, right=8, bottom=8), border_radius=10),
                    ft.Column([ft.Text("TRITUENT AUTO SHOWROOM", size=22, weight=ft.FontWeight.BOLD, color=theme["text"]), ft.Text("Đại lý ô tô chính hãng - Báo giá & Ưu đãi tốt nhất", size=12, color=theme["muted"])], spacing=2)
                ]),
                ft.Row([hotline_chip, theme_toggle, dang_ky_lai_thu_btn, tai_khoan_chip, btn_tab_showroom, btn_tab_user], spacing=12)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(height=6),
            ft.Divider(color=theme["border"], height=1),
            ft.Container(height=4),
            nav_menu_row,
        ], spacing=0),
        padding=ft.Padding(left=0, top=5, right=0, bottom=10),
        border=ft.Border(bottom=ft.BorderSide(1, theme["border"])),
    )

    # Force defaults on load: show all brands and clear search
    hang_da_chon = []
    loai_dang_chon = "Tất cả"
    try:
        search_input.value = ""
        search_input.update()
    except Exception:
        pass
    # ================= CHAT BOX AI (GROK - xAI) =================
    chat_lich_su = []   # lịch sử hội thoại gửi kèm API (role/content)
    chat_dang_mo = {"gia_tri": False}

    chat_messages_list = ft.ListView(
        expand=True, spacing=10, auto_scroll=True,
        padding=ft.Padding(left=4, top=4, right=4, bottom=4),
    )

    def them_bong_chat(noi_dung, la_nguoi_dung=True):
        bubble = ft.Container(
            content=ft.Text(
                noi_dung,
                color=theme["accent_text"] if la_nguoi_dung else theme["text"],
                size=13, selectable=True,
            ),
            bgcolor=theme["accent"] if la_nguoi_dung else theme["surface_alt"],
            padding=ft.Padding(left=12, top=8, right=12, bottom=8),
            border_radius=ft.BorderRadius(
                top_left=12, top_right=12,
                bottom_left=2 if la_nguoi_dung else 12,
                bottom_right=12 if la_nguoi_dung else 2,
            ),
            width=250,
        )
        row = ft.Row(
            [bubble],
            alignment=ft.MainAxisAlignment.END if la_nguoi_dung else ft.MainAxisAlignment.START,
        )
        chat_messages_list.controls.append(row)
        try:
            chat_messages_list.update()
        except Exception:
            pass
        return row

    async def cap_nhat_phan_hoi_chat(noi_dung_tra_loi, loading_row):
        try:
            chat_messages_list.controls.remove(loading_row)
        except Exception:
            pass
        them_bong_chat(noi_dung_tra_loi, la_nguoi_dung=False)
        chat_lich_su.append({"role": "assistant", "content": noi_dung_tra_loi})
        try:
            chat_messages_list.update()
        except Exception:
            pass

    def goi_grok_api_sync(loading_row):
        if not XAI_API_KEY:
            page.run_task(
                cap_nhat_phan_hoi_chat,
                "⚠️ Chưa cấu hình XAI_API_KEY. Vui lòng đặt biến môi trường XAI_API_KEY "
                "(hoặc dán trực tiếp API key vào biến XAI_API_KEY ở đầu file home_view.py) để kích hoạt trợ lý AI.",
                loading_row,
            )
            return
        try:
            import requests
        except ImportError:
            page.run_task(
                cap_nhat_phan_hoi_chat,
                "⚠️ Thiếu thư viện 'requests'. Vui lòng chạy: pip install requests",
                loading_row,
            )
            return
        try:
            payload = {
                "model": XAI_MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "Bạn là trợ lý ảo của Trituent Auto Showroom - đại lý ô tô chính hãng đa thương hiệu "
                            "(Toyota, Hyundai, VinFast...). Trả lời ngắn gọn, thân thiện, bằng tiếng Việt, giúp khách "
                            "tìm hiểu về xe, giá cả, khuyến mãi, lịch lái thử, bảo dưỡng, trạm sạc. Nếu không chắc "
                            "chắn về giá hoặc tồn kho chính xác, hãy đề nghị khách liên hệ hotline 1900 6363 hoặc "
                            "ghé showroom gần nhất để được tư vấn viên hỗ trợ."
                        ),
                    },
                    *chat_lich_su[-20:],
                ],
                "temperature": 0.7,
                "max_tokens": 500,
            }
            resp = requests.post(
                XAI_API_URL,
                headers={"Content-Type": "application/json", "Authorization": f"Bearer {XAI_API_KEY}"},
                json=payload, timeout=30,
            )
            if resp.status_code == 200:
                data = resp.json()
                noi_dung = data["choices"][0]["message"]["content"].strip()
            else:
                noi_dung = f"⚠️ Lỗi từ Grok API (mã {resp.status_code}). Vui lòng thử lại sau."
        except Exception as loi:
            noi_dung = f"⚠️ Không thể kết nối tới trợ lý AI ({type(loi).__name__}). Vui lòng kiểm tra kết nối mạng."
        page.run_task(cap_nhat_phan_hoi_chat, noi_dung, loading_row)

    def gui_tin_nhan_chat(e=None):
        noi_dung = (chat_input.value or "").strip()
        if not noi_dung:
            return
        chat_input.value = ""
        try:
            chat_input.update()
        except Exception:
            pass
        them_bong_chat(noi_dung, la_nguoi_dung=True)
        chat_lich_su.append({"role": "user", "content": noi_dung})
        loading_row = them_bong_chat("Đang trả lời...", la_nguoi_dung=False)
        threading.Thread(target=goi_grok_api_sync, args=(loading_row,), daemon=True).start()

    chat_input = ft.TextField(
        hint_text="Hỏi về xe, giá, khuyến mãi...",
        bgcolor=theme["surface_alt"], color=theme["text"], border_color=theme["border"],
        focused_border_color=theme["accent"], border_radius=20, expand=True,
        content_padding=ft.Padding(left=14, top=10, right=14, bottom=10),
        text_size=13,
        on_submit=gui_tin_nhan_chat,
    )
    chat_send_btn = ft.IconButton(icon=ft.Icons.SEND_ROUNDED, icon_color=theme["accent"], on_click=gui_tin_nhan_chat)

    def dong_mo_chat(e=None):
        chat_dang_mo["gia_tri"] = not chat_dang_mo["gia_tri"]
        chat_panel_container.visible = chat_dang_mo["gia_tri"]
        chat_fab_icon.name = ft.Icons.CLOSE_ROUNDED if chat_dang_mo["gia_tri"] else ft.Icons.CHAT_ROUNDED
        try:
            chat_panel_container.update()
            chat_fab_icon.update()
        except Exception:
            pass

    chat_fab_icon = ft.Icon(ft.Icons.CHAT_ROUNDED, color=theme["accent_text"], size=26)

    chat_fab = ft.Container(
        content=chat_fab_icon,
        width=56, height=56, border_radius=28,
        bgcolor=theme["accent"], alignment=ft.alignment.center,
        on_click=dong_mo_chat, ink=True,
        shadow=ft.BoxShadow(blur_radius=14, color="#00000066", offset=ft.Offset(0, 4)),
    )

    chat_panel_container = ft.Container(
        visible=False,
        width=340, height=460,
        bgcolor=theme["surface"], border_radius=16,
        border=ft.Border(
            top=ft.BorderSide(1, theme["border"]), bottom=ft.BorderSide(1, theme["border"]),
            left=ft.BorderSide(1, theme["border"]), right=ft.BorderSide(1, theme["border"]),
        ),
        padding=ft.Padding(left=12, top=12, right=12, bottom=12),
        shadow=ft.BoxShadow(blur_radius=20, color="#000000AA", offset=ft.Offset(0, 8)),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Row(
                            [ft.Icon(ft.Icons.SMART_TOY_ROUNDED, color=theme["accent"], size=20),
                             ft.Text("Trợ lý AI Showroom", weight=ft.FontWeight.BOLD, color=theme["text"], size=14)],
                            spacing=8,
                        ),
                        ft.IconButton(icon=ft.Icons.CLOSE_ROUNDED, icon_color=theme["muted"], icon_size=18, on_click=dong_mo_chat),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(color=theme["border"], height=1),
                ft.Container(content=chat_messages_list, expand=True),
                ft.Row([chat_input, chat_send_btn], spacing=4),
            ],
            spacing=8, expand=True,
        ),
    )

    them_bong_chat(
        "Xin chào! 👋 Tôi là trợ lý AI của Trituent Auto Showroom. Tôi có thể giúp bạn tìm hiểu về xe, "
        "giá cả, khuyến mãi hay đặt lịch lái thử. Bạn cần hỗ trợ gì ạ?",
        la_nguoi_dung=False,
    )

    chat_overlay = ft.Container(
        content=ft.Column(
            [chat_panel_container, ft.Container(height=10), chat_fab],
            horizontal_alignment=ft.CrossAxisAlignment.END,
        ),
        alignment=ft.alignment.bottom_right,
        margin=ft.Margin(0, 0, 20, 20),
        expand=True,
    )
    page.overlay.append(chat_overlay)
    # ================= HẾT CHAT BOX AI =================

    content_switcher.content = giao_dien_showroom
    page.add(header, khu_vuc_chua_noi_dung)
    
    cap_nhat_giao_dien_xe()

    # ================= CƠ CHẾ KHÔI PHỤC DỮ LIỆU ĐA LUỒNG TỰ ĐỘNG =================
    async def safe_ui_callback(moi_data, message, color_hex):
        nonlocal danh_sach_xe_goc
        if moi_data:
            danh_sach_xe_goc = moi_data
        status_indicator.value = message
        status_indicator.color = color_hex
        cap_nhat_giao_dien_xe()

    def fetch_supabase_data_sync():
        try:
            time.sleep(0.5) 
            try:
                from database.supabase_config import supabase_client
            except Exception as e_import:
                raise ImportError(f"Lỗi import: {e_import}")

            res = supabase_client.table("bang_xe_moi").select("*").execute()
            
            if res and hasattr(res, 'data') and isinstance(res.data, list) and len(res.data) > 0:
                page.run_task(safe_ui_callback, res.data, "✅ Dữ liệu trực tuyến đã được cập nhật!", "#4CAF50")
            else:
                page.run_task(safe_ui_callback, None, "💡 Hiển thị danh mục xe tham khảo.", "#FCA311")
                
        except Exception as he_thong_loi:
            try:
                page.run_task(safe_ui_callback, None, f"⚠️ Ngoại tuyến: {type(he_thong_loi).__name__}", "#E63946")
            except:
                pass

    threading.Thread(target=fetch_supabase_data_sync, daemon=True).start()