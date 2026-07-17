from supabase import create_client, Client

# Đã bỏ phần đuôi /rest/v1/ thừa ở URL
URL = "https://xmtbteucxtfvnknjxtqr.supabase.co"  
KEY = "sb_publishable_tFdcFn27u78GRAV5YymZ2Q_RviCtUoA" 

# Đổi tên biến thành supabase_client để khớp với các file view
supabase_client: Client = create_client(URL, KEY)