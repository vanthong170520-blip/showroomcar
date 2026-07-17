import requests
from bs4 import BeautifulSoup
from database.supabase_config import supabase_client

def cao_du_lieu_xe():
    print("🤖 Robot bắt đầu khởi động và quét dữ liệu...")

    # Giả lập dữ liệu cào được từ một trang web ô tô thực tế 
    # (Trong thực tế, bạn sẽ dùng requests.get(url) để lấy HTML về bóc tách)
    du_lieu_web_quet_duoc = [
        {
            "hang_xe": "Toyota",
            "ten_xe": "Corolla Cross",
            "phien_ban": "1.8V",
            "gia_niem_yet": 860000000,
            "thong_so": {"dong_co": "1.8L Xăng", "hop_so": "CVT", "so_cho": "5 chỗ"}
        },
        {
            "hang_xe": "Ford",
            "ten_xe": "Ranger",
            "phien_ban": "Wildtrak 2.0L",
            "gia_niem_yet": 979000000,
            "thong_so": {"dong_co": "2.0L Bi-Turbo", "hop_so": "Tự động 10 cấp", "so_cho": "5 chỗ"}
        },
        {
            "hang_xe": "Mitsubishi",
            "ten_xe": "Xpander",
            "phien_ban": "AT Premium",
            "gia_niem_yet": 658000000,
            "thong_so": {"dong_co": "1.5L MIVEC", "hop_so": "Tự động 4 cấp", "so_cho": "7 chỗ"}
        }
    ]

    # Đẩy dữ liệu tự động lên Supabase
    for data in du_lieu_web_quet_duoc:
        try:
            # Kiểm tra xem xe này đã có trong DB chưa để tránh trùng lặp
            check_exist = supabase_client.table("bang_xe_moi")\
                .select("*")\
                .eq("ten_xe", data["ten_xe"])\
                .eq("phien_ban", data["phien_ban"])\
                .execute()
            
            if len(check_exist.data) == 0:
                # Nếu chưa có thì thêm mới (Insert)
                supabase_client.table("bang_xe_moi").insert(data).execute()
                print(f"✅ Đã thêm mới: {data['hang_xe']} {data['ten_xe']} ({data['phien_ban']})")
            else:
                print(f"⏭️ Xe đã tồn tại, bỏ qua: {data['ten_xe']}")
                
        except Exception as e:
            print(f"❌ Lỗi khi lưu xe {data['ten_xe']}: {e}")

    print("🏁 Robot đã hoàn thành nhiệm vụ quét dữ liệu!")

if __name__ == "__main__":
    cao_du_lieu_xe()