# Treatment, outcome, estimand và vintage

CT0375 và CT0376 là tổng vốn và vốn khu vực Nhà nước thực hiện theo giá hiện hành,
cùng đơn vị tỷ đồng. D=100*CT0376/CT0375, mẫu số dương và tỷ trọng trong [0,100].
CT0064 là chỉ số phát triển GRDP tổng thể theo giá so sánh 2010 (%); Y=index−100.
Giữ định nghĩa Phase 1. Một điểm phần trăm tỷ trọng không là tăng 1% tương đối,
không xác định mức chi ngân sách; tử số tăng hoặc vốn khác giảm có thể cùng tăng D.
PLR là adjusted residual-variance-weighted slope; CF là conditional partial slope.
Causal interpretation cần exchangeability, intervention consistency, overlap và
no interference; chưa được mentor phê duyệt. Mandatory economic core là giả định
bảo vệ trước selection, không phải danh sách confounders đã xác minh.

Economic reference year kiểm tra được; publication vintage/release dates không có
trong CSV. Nguồn ghi ấn phẩm hồi tố, không chứng minh từng giá trị đã được công bố
tại t−1. Không bịa release dates; temporal validation vẫn là historical internal
sensitivity. Source switches/series-break flags không tự xác minh nguyên nhân sửa
GRDP. Dùng bảng growth_discrepancies_8.csv để review bản in với mentor.
