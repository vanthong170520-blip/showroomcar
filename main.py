import flet as ft
import os # BẮT BUỘC thêm dòng này để đọc port từ Render

from views.auth_view import show_auth
from views.home_view import show_home
from views.detail_view import show_detail
from views.admin_view import show_admin

def main(page: ft.Page):
    page.title = "Cẩm Nang Xe Ô Tô - Dự Án Thực Tế"
    # Lưu ý: page.window... chỉ có tác dụng khi chạy trên Desktop,
    # khi đẩy lên web (Render) các thông số này sẽ bị bỏ qua.
    page.window.width = 1100
    page.window.height = 750
    
    current_user = None

    # Hàm xử lý khi đăng xuất
    def dang_xuat():
        nonlocal current_user
        current_user = None
        go_to_auth()

    # Các hàm điều hướng
    def go_to_auth():
        show_auth(page, on_auth_success=xu_ly_sau_dang_nhap)

    def xu_ly_sau_dang_nhap(user_info):
        nonlocal current_user
        current_user = user_info
        if user_info["vai_tro"] == "admin":
            show_admin(page, on_logout=dang_xuat)
        else:
            go_to_home()

    def go_to_home():
        show_home(page, on_select_xe=go_to_detail, on_logout=dang_xuat)

    def go_to_detail(xe):
        show_detail(page, xe, on_back=go_to_home)

    # Điểm xuất phát của ứng dụng
    go_to_auth()

# Dòng này phải nằm HOÀN TOÀN BÊN NGOÀI hàm main
if __name__ == "__main__":
    # Lấy port do Render cấp. Nếu chạy ở máy cá nhân (local) sẽ tự dùng port 8000
    port = int(os.environ.get("PORT", 8000))
    
    # Dùng ft.run (ft.app đã deprecated) với các cấu hình tối ưu để tránh treo Loading trên Render.
    # web_renderer="html" không còn tồn tại ở bản Flet mới -> dùng ft.WebRenderer.CANVAS_KIT
    # (renderer mặc định, tương thích rộng và là lựa chọn thay thế gần nhất cho "html" cũ).
    ft.run(
        main,
        view=ft.AppView.WEB_BROWSER,
        host="0.0.0.0",
        port=port,
        web_renderer=ft.WebRenderer.CANVAS_KIT,
    )