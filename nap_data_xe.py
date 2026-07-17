import os
from database.supabase_config import supabase_client  # Import cấu hình kết nối của bạn

# Nhúng danh sách 30 xe của bạn vào đây
danh_sach_xe_goc = [
    # Toyota (10 mẫu)
    {"hang_xe": "Toyota", "ten_xe": "Vios", "phien_ban": "1.5G CVT", "loai_xe": "Xe Xăng", "gia_niem_yet": 545000000, "hinh_anh": "https://images.unsplash.com/photo-1617788138017-80ad40651399?w=900"},
    {"hang_xe": "Toyota", "ten_xe": "Corolla Cross", "phien_ban": "1.8V Hybrid", "loai_xe": "Hybrid", "gia_niem_yet": 860000000, "hinh_anh": "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?w=900"},
    {"hang_xe": "Toyota", "ten_xe": "Camry", "phien_ban": "2.0Q", "loai_xe": "Xe Xăng", "gia_niem_yet": 1040000000, "hinh_anh": "https://images.unsplash.com/photo-1549921296-3f2ad5fdb61f?w=900"},
    {"hang_xe": "Toyota", "ten_xe": "Fortuner", "phien_ban": "2.4L 4x2 AT", "loai_xe": "Xe Xăng", "gia_niem_yet": 1120000000, "hinh_anh": "https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?w=900"},
    {"hang_xe": "Toyota", "ten_xe": "Innova", "phien_ban": "2.0E", "loai_xe": "Xe Xăng", "gia_niem_yet": 848000000, "hinh_anh": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=900"},
    {"hang_xe": "Toyota", "ten_xe": "Raize", "phien_ban": "1.0 Turbo", "loai_xe": "Xe Xăng", "gia_niem_yet": 545000000, "hinh_anh": "https://images.unsplash.com/photo-1549921295-3f2ad5fdb61e?w=900"},
    {"hang_xe": "Toyota", "ten_xe": "Wigo", "phien_ban": "1.2MT", "loai_xe": "Xe Xăng", "gia_niem_yet": 392000000, "hinh_anh": "https://images.unsplash.com/photo-1483721310020-03333e577078?w=900"},
    {"hang_xe": "Toyota", "ten_xe": "Avanza", "phien_ban": "1.5MT", "loai_xe": "Xe Xăng", "gia_niem_yet": 512000000, "hinh_anh": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?w=900"},
    {"hang_xe": "Toyota", "ten_xe": "Yaris", "phien_ban": "1.5G", "loai_xe": "Xe Xăng", "gia_niem_yet": 630000000, "hinh_anh": "https://images.unsplash.com/photo-1525609004556-c46c7d6cf023?w=900"},
    {"hang_xe": "Toyota", "ten_xe": "Prius", "phien_ban": "Hybrid", "loai_xe": "Hybrid", "gia_niem_yet": 990000000, "hinh_anh": "https://images.unsplash.com/photo-1525609004556-0dc96b2d94f4?w=900"},

    # Hyundai (10 mẫu)
    {"hang_xe": "Hyundai", "ten_xe": "Ioniq 5", "phien_ban": "Prestige", "loai_xe": "Xe Điện", "gia_niem_yet": 1300000000, "hinh_anh": "https://images.unsplash.com/photo-1605559424843-9e4c228bf1c2?w=900"},
    {"hang_xe": "Hyundai", "ten_xe": "Santa Fe", "phien_ban": "2.2L Premium", "loai_xe": "Xe Dầu", "gia_niem_yet": 1199000000, "hinh_anh": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=900"},
    {"hang_xe": "Hyundai", "ten_xe": "Tucson", "phien_ban": "2.0L Deluxe", "loai_xe": "Xe Xăng", "gia_niem_yet": 860000000, "hinh_anh": "https://images.unsplash.com/photo-1493238792000-8113da705763?w=900"},
    {"hang_xe": "Hyundai", "ten_xe": "Kona", "phien_ban": "1.6L Turbo", "loai_xe": "Xe Xăng", "gia_niem_yet": 763000000, "hinh_anh": "https://images.unsplash.com/photo-1503736334956-4c8f8e92946d?w=900"},
    {"hang_xe": "Hyundai", "ten_xe": "Creta", "phien_ban": "1.5L Premium", "loai_xe": "Xe Xăng", "gia_niem_yet": 720000000, "hinh_anh": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?w=900"},
    {"hang_xe": "Hyundai", "ten_xe": "Elantra", "phien_ban": "1.6L Sport", "loai_xe": "Xe Xăng", "gia_niem_yet": 750000000, "hinh_anh": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=900"},
    {"hang_xe": "Hyundai", "ten_xe": "Staria", "phien_ban": "Premium", "loai_xe": "Xe Xăng", "gia_niem_yet": 1549000000, "hinh_anh": "https://images.unsplash.com/photo-1525609004556-c46c7d6cf023?w=900"},
    {"hang_xe": "Hyundai", "ten_xe": "Porter", "phien_ban": "125PS", "loai_xe": "Xe Dầu", "gia_niem_yet": 530000000, "hinh_anh": "https://images.unsplash.com/photo-1549921296-3f2ad5fdb61f?w=900"},
    {"hang_xe": "Hyundai", "ten_xe": "Grand i10", "phien_ban": "1.2MT", "loai_xe": "Xe Xăng", "gia_niem_yet": 415000000, "hinh_anh": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?w=900"},
    {"hang_xe": "Hyundai", "ten_xe": "Accent", "phien_ban": "1.4MT", "loai_xe": "Xe Xăng", "gia_niem_yet": 499000000, "hinh_anh": "https://images.unsplash.com/photo-1605559424843-9e4c228bf1c2?w=900"},

    # VinFast (10 mẫu)
    {"hang_xe": "VinFast", "ten_xe": "VF 8", "phien_ban": "Plus", "loai_xe": "Xe Điện", "gia_niem_yet": 1259000000, "hinh_anh": "https://images.unsplash.com/photo-1698059902326-80f4f9f4d715?w=900"},
    {"hang_xe": "VinFast", "ten_xe": "VF 9", "phien_ban": "Eco", "loai_xe": "Xe Điện", "gia_niem_yet": 1590000000, "hinh_anh": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=900"},
    {"hang_xe": "VinFast", "ten_xe": "VF e34", "phien_ban": "Standard", "loai_xe": "Xe Điện", "gia_niem_yet": 590000000, "hinh_anh": "https://images.unsplash.com/photo-1605559424843-9e4c228bf1c2?w=900"},
    {"hang_xe": "VinFast", "ten_xe": "VF e36", "phien_ban": "Plus", "loai_xe": "Xe Điện", "gia_niem_yet": 899000000, "hinh_anh": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=900"},
    {"hang_xe": "VinFast", "ten_xe": "VF 5", "phien_ban": "Base", "loai_xe": "Xe Điện", "gia_niem_yet": 749000000, "hinh_anh": "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?w=900"},
    {"hang_xe": "VinFast", "ten_xe": "VF 7", "phien_ban": "Deluxe", "loai_xe": "Xe Điện", "gia_niem_yet": 1199000000, "hinh_anh": "https://images.unsplash.com/photo-1503736334956-4c8f8e92946d?w=900"},
    {"hang_xe": "VinFast", "ten_xe": "Fadil", "phien_ban": "Base", "loai_xe": "Xe Xăng", "gia_niem_yet": 429000000, "hinh_anh": "https://images.unsplash.com/photo-1493238792000-8113da705763?w=900"},
    {"hang_xe": "VinFast", "ten_xe": "Lux A2.0", "phien_ban": "Premium", "loai_xe": "Xe Xăng", "gia_niem_yet": 1290000000, "hinh_anh": "https://images.unsplash.com/photo-1549921296-3f2ad5fdb61f?w=900"},
    {"hang_xe": "VinFast", "ten_xe": "Lux SA2.0", "phien_ban": "Base", "loai_xe": "Xe Xăng", "gia_niem_yet": 1699000000, "hinh_anh": "https://images.unsplash.com/photo-1525609004556-c46c7d6cf023?w=900"},
    {"hang_xe": "VinFast", "ten_xe": "President", "phien_ban": "Luxury", "loai_xe": "Xe Xăng", "gia_niem_yet": 1799000000, "hinh_anh": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?w=900"},
]

def map_va_insert_du_lieu():
    # Chuyển đổi tên khoá 'hinh_anh' thành 'link_anh' và loại bỏ 'id' (để Supabase tự sinh ID tự tăng)
    danh_sach_hop_le = []
    for xe in danh_sach_xe_goc:
        danh_sach_hop_le.append({
            "hang_xe": xe["hang_xe"],
            "ten_xe": xe["ten_xe"],
            "phien_ban": xe["phien_ban"],
            "loai_xe": xe["loai_xe"],
            "gia_niem_yet": xe["gia_niem_yet"],
            "link_anh": xe["hinh_anh"]  # <-- Đồng bộ sang cột link_anh của bạn
        })
    
    try:
        print("🔄 Đang gửi dữ liệu hàng loạt lên Supabase...")
        res = supabase_client.table("bang_xe_moi").insert(danh_sach_hop_le).execute()
        print(f"🎉 Thành công! Đã thêm {len(res.data)} xe mới vào bảng.")
    except Exception as e:
        print(f"❌ Thất bại: {e}")

if __name__ == "__main__":
    map_va_insert_du_lieu()