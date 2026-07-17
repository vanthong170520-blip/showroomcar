import flet as ft
from database.supabase_config import supabase_client

# ==================== BẢNG MÀU (đồng bộ với home_view.py) ====================
COLORS = {
    "page_bg": "#111115",
    "surface": "#1B1B21",
    "surface_alt": "#1F1F26",
    "border": "#2D2D35",
    "text": "#FFFFFF",
    "muted": "#A0A0A5",
    "accent": "#FCA311",
    "accent_text": "#15151a",
    "danger": "#E63946",
    "success": "#4CAF50",
}

DANH_SACH_LOAI_XE = ["Xe Xăng", "Xe Dầu", "Hybrid", "Xe Điện"]


def show_admin(page: ft.Page, on_logout):
    page.clean()
    page.scroll = ft.ScrollMode.AUTO
    page.bgcolor = COLORS["page_bg"]

    # ==================== STATE ====================
    danh_sach_xe_goc = []          # dữ liệu gốc lấy từ Supabase
    tu_khoa_tim_kiem = ""
    hang_dang_loc = "Tất cả"
    dang_sua_id = None              # id xe đang được sửa (None = đang ở chế độ thêm mới)

    # ==================== WIDGET: THỐNG KÊ NHANH ====================
    def the_thong_ke(icon, nhan, gia_tri, mau):
        return ft.Container(
            content=ft.Row([
                ft.Container(
                    content=ft.Icon(icon, color=mau, size=22),
                    bgcolor=COLORS["surface_alt"], padding=10, border_radius=10,
                ),
                ft.Column([
                    ft.Text(nhan, size=11, color=COLORS["muted"]),
                    ft.Text(gia_tri, size=16, weight=ft.FontWeight.BOLD, color=COLORS["text"]),
                ], spacing=2),
            ], spacing=12),
            bgcolor=COLORS["surface"], border_radius=12, padding=14,
            border=ft.Border(top=ft.BorderSide(1, COLORS["border"]), bottom=ft.BorderSide(1, COLORS["border"]),
                              left=ft.BorderSide(1, COLORS["border"]), right=ft.BorderSide(1, COLORS["border"])),
            expand=True,
        )

    the_tong_so_xe = the_thong_ke(ft.Icons.DIRECTIONS_CAR_ROUNDED, "TỔNG SỐ XE", "0", COLORS["accent"])
    the_tong_gia_tri = the_thong_ke(ft.Icons.PAYMENTS_ROUNDED, "TỔNG GIÁ TRỊ KHO", "0 đ", COLORS["success"])
    the_so_hang = the_thong_ke(ft.Icons.FACTORY_ROUNDED, "SỐ HÃNG XE", "0", "#4EA8DE")

    # ==================== FORM THÊM / SỬA XE ====================
    tieu_de_form = ft.Text("➕ THÊM XE MỚI VÀO CẨM NANG", size=14, weight=ft.FontWeight.BOLD, color=COLORS["accent"])

    def o_nhap(label, **kwargs):
        return ft.TextField(
            label=label, bgcolor=COLORS["surface_alt"], color=COLORS["text"],
            border_color=COLORS["border"], focused_border_color=COLORS["accent"],
            label_style=ft.TextStyle(color=COLORS["muted"]), border_radius=8,
            **kwargs,
        )

    hang_input = o_nhap("Hãng xe (Ví dụ: Toyota)")
    ten_input = o_nhap("Tên xe (Ví dụ: Vios)")
    ban_input = o_nhap("Phiên bản (Ví dụ: 1.5E)")
    gia_input = o_nhap("Giá niêm yết (VNĐ)", keyboard_type=ft.KeyboardType.NUMBER)
    hinh_anh_input = o_nhap("Link hình ảnh (URL)")
    dong_co_input = o_nhap("Động cơ (VD: 1.5L, Motor điện...)")
    hop_so_input = o_nhap("Hộp số (VD: CVT, AT, MT...)")
    loai_xe_dropdown = ft.Dropdown(
        label="Loại xe", value=DANH_SACH_LOAI_XE[0],
        bgcolor=COLORS["surface_alt"], color=COLORS["text"], border_color=COLORS["border"],
        focused_border_color=COLORS["accent"], label_style=ft.TextStyle(color=COLORS["muted"]),
        border_radius=8,
        options=[ft.dropdown.Option(l) for l in DANH_SACH_LOAI_XE],
    )

    canh_bao_form = ft.Text("", color=COLORS["danger"], size=12)

    def don_form():
        nonlocal dang_sua_id
        dang_sua_id = None
        hang_input.value = ""
        ten_input.value = ""
        ban_input.value = ""
        gia_input.value = ""
        hinh_anh_input.value = ""
        dong_co_input.value = ""
        hop_so_input.value = ""
        loai_xe_dropdown.value = DANH_SACH_LOAI_XE[0]
        tieu_de_form.value = "➕ THÊM XE MỚI VÀO CẨM NANG"
        nut_luu.text = "XÁC NHẬN THÊM XE"
        nut_luu.icon = ft.Icons.ADD_CIRCLE_ROUNDED
        nut_huy_sua.visible = False
        canh_bao_form.value = ""
        page.update()

    def bat_dau_sua(xe):
        nonlocal dang_sua_id
        dang_sua_id = xe.get("id")
        hang_input.value = str(xe.get("hang_xe", ""))
        ten_input.value = str(xe.get("ten_xe", ""))
        ban_input.value = str(xe.get("phien_ban", ""))
        gia_input.value = str(xe.get("gia_niem_yet", "") or "")
        hinh_anh_input.value = str(xe.get("hinh_anh", ""))
        thong_so = xe.get("thong_so") or {}
        if not isinstance(thong_so, dict):
            thong_so = {}
        dong_co_input.value = str(thong_so.get("dong_co", ""))
        hop_so_input.value = str(thong_so.get("hop_so", ""))
        loai_xe_dropdown.value = xe.get("loai_xe") or DANH_SACH_LOAI_XE[0]
        tieu_de_form.value = f"✏️ ĐANG SỬA: {xe.get('hang_xe','')} {xe.get('ten_xe','')}"
        nut_luu.text = "LƯU THAY ĐỔI"
        nut_luu.icon = ft.Icons.SAVE_ROUNDED
        nut_huy_sua.visible = True
        canh_bao_form.value = ""
        page.update()
        try:
            page.scroll_to(offset=0, duration=300)
        except Exception:
            pass

    # ==================== TẢI DỮ LIỆU ====================
    danh_sach_xe_view = ft.Column(spacing=8)
    dang_tai_indicator = ft.ProgressRing(width=18, height=18, stroke_width=2, color=COLORS["accent"], visible=False)
    o_tim_kiem = ft.TextField(
        hint_text="🔍 Tìm theo hãng hoặc tên xe...", bgcolor=COLORS["surface_alt"], color=COLORS["text"],
        border_color=COLORS["border"], focused_border_color=COLORS["accent"], border_radius=8,
        expand=True, dense=True,
    )
    loc_hang_dropdown = ft.Dropdown(
        label="Lọc theo hãng", value="Tất cả",
        bgcolor=COLORS["surface_alt"], color=COLORS["text"], border_color=COLORS["border"],
        focused_border_color=COLORS["accent"], label_style=ft.TextStyle(color=COLORS["muted"]),
        border_radius=8, width=220,
        options=[ft.dropdown.Option("Tất cả")],
    )

    def cap_nhat_thong_ke():
        tong = len(danh_sach_xe_goc)
        tong_gia_tri = sum(int(x.get("gia_niem_yet", 0) or 0) for x in danh_sach_xe_goc)
        so_hang = len({str(x.get("hang_xe", "")).strip() for x in danh_sach_xe_goc if x.get("hang_xe")})
        the_tong_so_xe.content.controls[1].controls[1].value = f"{tong}"
        the_tong_gia_tri.content.controls[1].controls[1].value = f"{tong_gia_tri:,} đ"
        the_so_hang.content.controls[1].controls[1].value = f"{so_hang}"

    def cap_nhat_dropdown_hang():
        hangs = sorted({str(x.get("hang_xe", "")).strip() for x in danh_sach_xe_goc if x.get("hang_xe")})
        loc_hang_dropdown.options = [ft.dropdown.Option("Tất cả")] + [ft.dropdown.Option(h) for h in hangs]
        if loc_hang_dropdown.value not in ["Tất cả"] + hangs:
            loc_hang_dropdown.value = "Tất cả"

    def hien_thi_danh_sach():
        danh_sach_xe_view.controls.clear()
        du_lieu_loc = danh_sach_xe_goc

        if hang_dang_loc != "Tất cả":
            du_lieu_loc = [x for x in du_lieu_loc if str(x.get("hang_xe", "")) == hang_dang_loc]
        if tu_khoa_tim_kiem.strip():
            tk = tu_khoa_tim_kiem.strip().lower()
            du_lieu_loc = [
                x for x in du_lieu_loc
                if tk in str(x.get("hang_xe", "")).lower() or tk in str(x.get("ten_xe", "")).lower()
            ]

        if not du_lieu_loc:
            danh_sach_xe_view.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Icon(ft.Icons.SEARCH_OFF_ROUNDED, color=COLORS["muted"], size=32),
                        ft.Text("Không tìm thấy xe phù hợp." if danh_sach_xe_goc else "Chưa có dữ liệu xe nào.",
                                color=COLORS["muted"], size=13),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6),
                    alignment=ft.Alignment.CENTER, padding=30,
                )
            )
        else:
            for xe in du_lieu_loc:
                danh_sach_xe_view.controls.append(dong_xe(xe))

        page.update()

    def dong_xe(xe):
        hang = str(xe.get("hang_xe", ""))
        ten = str(xe.get("ten_xe", ""))
        phien = str(xe.get("phien_ban", ""))
        gia = int(xe.get("gia_niem_yet", 0) or 0)
        loai = str(xe.get("loai_xe", "") or "—")
        hinh = xe.get("hinh_anh")

        anh_widget = ft.Container(
            content=ft.Image(src=hinh, fit=ft.ImageFit.COVER, border_radius=8) if hinh else ft.Icon(
                ft.Icons.DIRECTIONS_CAR_ROUNDED, color=COLORS["muted"], size=24),
            width=52, height=52, bgcolor=COLORS["surface_alt"], border_radius=8, alignment=ft.Alignment.CENTER,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        )

        return ft.Container(
            content=ft.Row([
                anh_widget,
                ft.Column([
                    ft.Row([
                        ft.Text(hang.upper(), size=11, weight=ft.FontWeight.BOLD, color=COLORS["accent"]),
                        ft.Container(
                            content=ft.Text(loai, size=10, color=COLORS["text"]),
                            bgcolor=COLORS["surface_alt"], padding=ft.Padding(left=8, top=2, right=8, bottom=2),
                            border_radius=10,
                        ),
                    ], spacing=8),
                    ft.Text(f"{ten}  ·  {phien}", size=14, weight=ft.FontWeight.W_600, color=COLORS["text"]),
                    ft.Text(f"{gia:,} đ", size=13, color=COLORS["success"]),
                ], spacing=3, expand=True),
                ft.IconButton(icon=ft.Icons.EDIT_ROUNDED, icon_color=COLORS["accent"], tooltip="Sửa xe",
                              on_click=lambda e, x=xe: bat_dau_sua(x)),
                ft.IconButton(icon=ft.Icons.DELETE_FOREVER_ROUNDED, icon_color=COLORS["danger"], tooltip="Xóa xe",
                              on_click=lambda e, x=xe: mo_dialog_xoa(x)),
            ], alignment=ft.MainAxisAlignment.START, vertical_alignment=ft.CrossAxisAlignment.CENTER, spacing=14),
            padding=12, bgcolor=COLORS["surface"], border_radius=10,
            border=ft.Border(top=ft.BorderSide(1, COLORS["border"]), bottom=ft.BorderSide(1, COLORS["border"]),
                              left=ft.BorderSide(1, COLORS["border"]), right=ft.BorderSide(1, COLORS["border"])),
        )

    def tai_danh_sach_quan_ly():
        nonlocal danh_sach_xe_goc
        dang_tai_indicator.visible = True
        page.update()
        try:
            res = supabase_client.table("bang_xe_moi").select("*").execute()
            du_lieu = res.data or []
            try:
                du_lieu = sorted(du_lieu, key=lambda x: x.get("id", 0) or 0, reverse=True)
            except Exception:
                pass
            danh_sach_xe_goc = du_lieu
        except Exception as e:
            danh_sach_xe_goc = []
            hien_thong_bao(f"❌ Lỗi tải dữ liệu: {e}", COLORS["danger"])
        dang_tai_indicator.visible = False
        cap_nhat_thong_ke()
        cap_nhat_dropdown_hang()
        hien_thi_danh_sach()

    # ==================== THÔNG BÁO ====================
    def hien_thong_bao(noi_dung, mau):
        setattr(page, "snack_bar", ft.SnackBar(ft.Text(noi_dung, color="white"), bgcolor=mau))
        getattr(page, "snack_bar").open = True
        page.update()

    # ==================== LƯU (THÊM MỚI / SỬA) ====================
    def validate_form():
        if not hang_input.value or not hang_input.value.strip():
            return "Vui lòng nhập hãng xe."
        if not ten_input.value or not ten_input.value.strip():
            return "Vui lòng nhập tên xe."
        if not gia_input.value or not str(gia_input.value).strip():
            return "Vui lòng nhập giá niêm yết."
        try:
            gia = int(str(gia_input.value).replace(",", "").strip())
            if gia <= 0:
                return "Giá niêm yết phải lớn hơn 0."
        except ValueError:
            return "Giá niêm yết phải là số nguyên hợp lệ."
        return None

    def luu_xe(e):
        loi = validate_form()
        if loi:
            canh_bao_form.value = f"⚠️ {loi}"
            page.update()
            return
        canh_bao_form.value = ""

        du_lieu = {
            "hang_xe": hang_input.value.strip(),
            "ten_xe": ten_input.value.strip(),
            "phien_ban": (ban_input.value or "").strip(),
            "gia_niem_yet": int(str(gia_input.value).replace(",", "").strip()),
            "loai_xe": loai_xe_dropdown.value,
            "hinh_anh": (hinh_anh_input.value or "").strip() or None,
            "thong_so": {
                "dong_co": (dong_co_input.value or "Chưa cập nhật").strip() or "Chưa cập nhật",
                "hop_so": (hop_so_input.value or "Chưa cập nhật").strip() or "Chưa cập nhật",
            },
        }

        try:
            if dang_sua_id is not None:
                supabase_client.table("bang_xe_moi").update(du_lieu).eq("id", dang_sua_id).execute()
                hien_thong_bao("✅ Đã cập nhật thông tin xe.", COLORS["success"])
            else:
                supabase_client.table("bang_xe_moi").insert(du_lieu).execute()
                hien_thong_bao("✅ Đã thêm xe mới vào cẩm nang.", COLORS["success"])
            don_form()
            tai_danh_sach_quan_ly()
        except Exception as ex:
            hien_thong_bao(f"❌ Lỗi lưu dữ liệu: {ex}", COLORS["danger"])

    # ==================== XÓA (CÓ XÁC NHẬN) ====================
    def mo_dialog_xoa(xe):
        def xac_nhan_xoa(e):
            dialog.open = False
            page.update()
            try:
                supabase_client.table("bang_xe_moi").delete().eq("id", xe.get("id")).execute()
                hien_thong_bao("🗑️ Đã xóa xe khỏi cẩm nang.", COLORS["success"])
                tai_danh_sach_quan_ly()
            except Exception as ex:
                hien_thong_bao(f"❌ Lỗi xóa xe: {ex}", COLORS["danger"])

        def dong_dialog(e):
            dialog.open = False
            page.update()

        dialog = ft.AlertDialog(
            modal=True,
            bgcolor=COLORS["surface"],
            title=ft.Row([ft.Icon(ft.Icons.WARNING_ROUNDED, color=COLORS["danger"]), ft.Text("Xác nhận xóa xe", color=COLORS["text"])]),
            content=ft.Text(
                f"Bạn có chắc muốn xóa \"{xe.get('hang_xe','')} {xe.get('ten_xe','')}\" khỏi cẩm nang? Hành động này không thể hoàn tác.",
                color=COLORS["muted"],
            ),
            actions=[
                ft.TextButton("Hủy", on_click=dong_dialog, style=ft.ButtonStyle(color=COLORS["muted"])),
                ft.ElevatedButton("Xóa xe", bgcolor=COLORS["danger"], color="white", on_click=xac_nhan_xoa),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        page.overlay.append(dialog)
        dialog.open = True
        page.update()

    # ==================== SỰ KIỆN TÌM KIẾM / LỌC ====================
    def on_tim_kiem_thay_doi(e):
        nonlocal tu_khoa_tim_kiem
        tu_khoa_tim_kiem = e.control.value or ""
        hien_thi_danh_sach()

    def on_loc_hang_thay_doi(e):
        nonlocal hang_dang_loc
        hang_dang_loc = e.control.value
        hien_thi_danh_sach()

    o_tim_kiem.on_change = on_tim_kiem_thay_doi
    loc_hang_dropdown.on_change = on_loc_hang_thay_doi

    # ==================== NÚT HÀNH ĐỘNG ====================
    nut_luu = ft.ElevatedButton(
        "XÁC NHẬN THÊM XE", icon=ft.Icons.ADD_CIRCLE_ROUNDED,
        bgcolor=COLORS["accent"], color=COLORS["accent_text"], on_click=luu_xe,
    )
    nut_huy_sua = ft.OutlinedButton(
        "Hủy sửa", icon=ft.Icons.CLOSE_ROUNDED, visible=False, on_click=lambda e: don_form(),
        style=ft.ButtonStyle(color=COLORS["muted"]),
    )
    nut_lam_moi = ft.IconButton(
        icon=ft.Icons.REFRESH_ROUNDED, icon_color=COLORS["muted"], tooltip="Tải lại danh sách",
        on_click=lambda e: tai_danh_sach_quan_ly(),
    )

    # ==================== BỐ CỤC TRANG ====================
    page.add(
        ft.Row(controls=[
            ft.Row(controls=[
                ft.Icon(ft.Icons.ADMIN_PANEL_SETTINGS, color=COLORS["danger"], size=32),
                ft.Text("HỆ THỐNG QUẢN TRỊ - ADMIN CONTROL PANEL", size=20, weight=ft.FontWeight.BOLD, color=COLORS["text"]),
            ]),
            ft.ElevatedButton(
                content=ft.Row(controls=[ft.Icon(ft.Icons.LOGOUT, size=16), ft.Text("ĐĂNG XUẤT")], spacing=6),
                style=ft.ButtonStyle(bgcolor=COLORS["danger"], color="white"),
                on_click=lambda e: on_logout(),
            ),
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),

        ft.Divider(color=COLORS["border"]),

        # ---- Thống kê nhanh ----
        ft.ResponsiveRow(controls=[
            ft.Container(content=the_tong_so_xe, col={"sm": 12, "md": 4}),
            ft.Container(content=the_tong_gia_tri, col={"sm": 12, "md": 4}),
            ft.Container(content=the_so_hang, col={"sm": 12, "md": 4}),
        ], spacing=12, run_spacing=12),

        ft.Container(height=16),

        # ---- Form thêm / sửa ----
        ft.Container(
            content=ft.Column([
                ft.Row([tieu_de_form, dang_tai_indicator], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.ResponsiveRow(controls=[
                    ft.Container(content=hang_input, col={"sm": 6, "md": 3}),
                    ft.Container(content=ten_input, col={"sm": 6, "md": 3}),
                    ft.Container(content=ban_input, col={"sm": 6, "md": 3}),
                    ft.Container(content=gia_input, col={"sm": 6, "md": 3}),
                ], spacing=10, run_spacing=10),
                ft.ResponsiveRow(controls=[
                    ft.Container(content=loai_xe_dropdown, col={"sm": 6, "md": 3}),
                    ft.Container(content=hinh_anh_input, col={"sm": 6, "md": 3}),
                    ft.Container(content=dong_co_input, col={"sm": 6, "md": 3}),
                    ft.Container(content=hop_so_input, col={"sm": 6, "md": 3}),
                ], spacing=10, run_spacing=10),
                canh_bao_form,
                ft.Row([nut_luu, nut_huy_sua], spacing=10),
            ], spacing=12),
            bgcolor=COLORS["surface"], border_radius=12, padding=16,
            border=ft.Border(top=ft.BorderSide(1, COLORS["border"]), bottom=ft.BorderSide(1, COLORS["border"]),
                              left=ft.BorderSide(1, COLORS["border"]), right=ft.BorderSide(1, COLORS["border"])),
        ),

        ft.Container(height=20),

        # ---- Danh sách xe + tìm kiếm/lọc ----
        ft.Row([
            ft.Text("📋 DANH SÁCH DÒNG XE HIỆN TẠI", size=14, weight=ft.FontWeight.BOLD, color=COLORS["muted"]),
            nut_lam_moi,
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Row([o_tim_kiem, loc_hang_dropdown], spacing=10),
        ft.Container(height=8),
        danh_sach_xe_view,
    )

    tai_danh_sach_quan_ly()