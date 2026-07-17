import flet as ft
import threading
import time
from typing import Any
from database.supabase_config import supabase_client

def show_auth(page: ft.Page, on_auth_success):
    page.clean()
    page.bgcolor = "#1E1E24"
    
    # Các ô nhập liệu
    email_input = ft.TextField(label="Email", bgcolor="#2A2A32", color="white", border_color="#3A3A42", focused_border_color="#FCA311")
    password_input = ft.TextField(label="Mật khẩu", password=True, can_reveal_password=True, bgcolor="#2A2A32", color="white", border_color="#3A3A42", focused_border_color="#FCA311")
    error_text = ft.Text("", color="red", size=13)
    
    # Vòng xoay tiến trình hiển thị khi đang xác thực mạng
    loading_indicator = ft.ProgressRing(width=20, height=20, stroke_width=2, visible=False, color="#FCA311")

    # ================= HÀM UTILS BẤT ĐỒNG BỘ (FIX LỖI COROUTINE) =================
    async def update_ui_safe(text, color, loading_visible):
        error_text.value = text
        error_text.color = color
        loading_indicator.visible = loading_visible
        page.update()

    async def trigger_auth_success(user_found):
        if on_auth_success:
            on_auth_success(user_found)

    # ================= 1. XỬ LÝ ĐĂNG NHẬP (THREADING ĐỒNG BỘ AN TOÀN) =================
    def chay_dong_bo_dang_nhap():
        # Gọi hàm async thông qua run_task hợp lệ
        page.run_task(update_ui_safe, "⏳ Đang xác thực tài khoản...", "#FCA311", True)
        
        try:
            # Truy vấn đồng bộ trực tiếp tài khoản từ Supabase
            res = supabase_client.table("tai_khoan").select("*").execute()
            
            user_found = None
            if res and hasattr(res, 'data') and res.data:
                for u in res.data:
                    if isinstance(u, dict):
                        u_any: dict[str, Any] = u
                        if u_any.get("email") == email_input.value.strip():
                            user_found = u_any
                            break
            
            if user_found and user_found["mat_khau"] == password_input.value:
                page.run_task(update_ui_safe, "✅ Đăng nhập thành công!", "green", False)
                time.sleep(0.2)  # Trì hoãn một chút tạo hiệu ứng mượt
                
                # Chuyển trang an toàn
                page.run_task(trigger_auth_success, user_found)
                return
            else:
                page.run_task(update_ui_safe, "❌ Email hoặc mật khẩu không chính xác!", "red", False)
        except Exception as ex:
            page.run_task(update_ui_safe, f"❌ Lỗi kết nối máy chủ: {ex}", "red", False)

    def xu_ly_dang_nhap(e):
        if not email_input.value or not password_input.value:
            error_text.value = "❌ Vui lòng điền đầy đủ thông tin"
            error_text.color = "red"
            page.update()
            return
        threading.Thread(target=chay_dong_bo_dang_nhap, daemon=True).start()

    # ================= 2. XỬ LÝ ĐĂNG KÝ (THREADING ĐỒNG BỘ AN TOÀN) =================
    def chay_dong_bo_dang_ky():
        page.run_task(update_ui_safe, "⏳ Đang khởi tạo tài khoản...", "#FCA311", True)
        try:
            check = supabase_client.table("tai_khoan").select("*").execute()
            exists = False
            if check.data:
                for u in check.data:
                    if isinstance(u, dict) and u.get("email") == email_input.value.strip():
                        exists = True
                        break
            
            if exists:
                page.run_task(update_ui_safe, "❌ Email này đã được đăng ký!", "red", False)
            else:
                supabase_client.table("tai_khoan").insert({
                    "email": email_input.value.strip(), 
                    "mat_khau": password_input.value, 
                    "vai_tro": "user"
                }).execute()
                page.run_task(update_ui_safe, "✅ Đăng ký thành công! Hãy bấm Đăng nhập.", "#4CAF50", False)
        except Exception as ex:
            page.run_task(update_ui_safe, f"❌ Lỗi đăng ký: {ex}", "red", False)

    def xu_ly_dang_ky(e):
        if not email_input.value or not password_input.value:
            error_text.value = "❌ Vui lòng điền đầy đủ thông tin!"
            error_text.color = "red"
            page.update()
            return
        threading.Thread(target=chay_dong_bo_dang_ky, daemon=True).start()

    # ================= 3. XỬ LÝ QUÊN MẬT KHẨU (THREADING ĐỒNG BỘ AN TOÀN) =================
    def chay_dong_bo_quen_mat_khau():
        page.run_task(update_ui_safe, "⏳ Đang kiểm tra...", "#FCA311", True)
        try:
            res = supabase_client.table("tai_khoan").select("*").execute()
            user_found = None
            if res.data:
                for u in res.data:
                    if isinstance(u, dict):
                        u_any: dict[str, Any] = u
                        if u_any.get("email") == email_input.value.strip():
                            user_found = u_any
                            break
                        
            if user_found:
                page.run_task(update_ui_safe, f"🔑 Mật khẩu của bạn là: {user_found.get('mat_khau')}", "#4CAF50", False)
            else:
                page.run_task(update_ui_safe, "❌ Không tìm thấy tài khoản với Email này!", "red", False)
        except Exception as ex:
            page.run_task(update_ui_safe, f"❌ Lỗi: {ex}", "red", False)

    def quen_mat_khau(e):
        if not email_input.value:
            error_text.value = "💡 Vui lòng nhập Email vào ô trên rồi bấm lại Quên mật khẩu!"
            error_text.color = "#A0A0A5"
            page.update()
            return
        threading.Thread(target=chay_dong_bo_quen_mat_khau, daemon=True).start()

    # Khối giao diện chính (Form đăng nhập)
    auth_card = ft.Container(
        content=ft.Column(controls=[
            ft.Row(controls=[
                ft.Icon(ft.Icons.LOCK_PERSON_OUTLINED, color="#FCA311", size=30), 
                ft.Text("HỆ THỐNG XÁC THỰC", size=20, weight=ft.FontWeight.BOLD, color="white")
            ]),
            ft.Container(height=10),
            email_input,
            password_input,
            ft.Row(controls=[loading_indicator, error_text], alignment=ft.MainAxisAlignment.START, spacing=10),
            ft.Container(height=10),
            ft.Row(controls=[
                ft.ElevatedButton("Đăng nhập", bgcolor="#FCA311", color="black", on_click=xu_ly_dang_nhap, expand=True),
                ft.OutlinedButton("Đăng ký", style=ft.ButtonStyle(color="white"), on_click=xu_ly_dang_ky, expand=True)
            ]),
            ft.TextButton("Quên mật khẩu?", style=ft.ButtonStyle(color="#A0A0A5"), on_click=quen_mat_khau)
        ], spacing=10),
        padding=25,
        bgcolor="#2A2A32",
        border_radius=15,
        border=ft.Border(top=ft.BorderSide(1, "#3A3A42"), bottom=ft.BorderSide(1, "#3A3A42"), left=ft.BorderSide(1, "#3A3A42"), right=ft.BorderSide(1, "#3A3A42")),
        width=400
    )

    page.add(
        ft.Row(
            controls=[
                ft.Column(
                    controls=[auth_card],
                    alignment=ft.MainAxisAlignment.CENTER,
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            expand=True
        )
    )
    page.update()