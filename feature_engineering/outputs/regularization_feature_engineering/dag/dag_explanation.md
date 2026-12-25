# Giải thích DAG đề xuất

Đây là đồ thị giả định, không phải causal discovery. Tất cả cạnh nét đứt là
`PLAUSIBLE`, chưa được xác minh trong bối cảnh tỉnh Việt Nam. D là tỷ trọng đầu tư
Nhà nước tại t, Y là tăng trưởng GRDP thực tổng thể tại t+1. X đo tại t−1; H là
lịch sử treatment. M biểu diễn cơ chế hạ tầng/năng suất sau treatment: không kiểm
soát M khi nhắm tác động tổng. Mediator chưa được đo hoặc ước lượng trong pipeline.

Candidate adjustment set là các biến X(t−1), lịch sử đầu tư H, vùng và năm. Không
có economic confounder nào đã được xác nhận bắt buộc. Vùng và năm được giữ theo
thiết kế. Các đường D ← X → Y, D ← H → Y và D ← R → Y có thể được chặn nếu các
giả định DAG và đo lường đúng. D ← U → Y còn mở; năm/vùng không thay thế province
fixed effects và không giải quyết được confounding biến thiên theo tỉnh–năm.
Không tuyên bố adjustment set đầy đủ, positivity hay no-interference được xác lập.

Potential effect modifiers được đánh dấu riêng: đô thị hóa, GRDP thực/người,
tỷ lệ lao động qua đào tạo, đầu tư/GRDP và cơ cấu công nghiệp trước treatment.
Không vẽ cạnh “moderator → treatment effect” như một node DAG thông thường.

Nhóm kinh tế và từng biến được ánh xạ trong data_dictionary.csv và
variable_node_mapping.csv. Nhóm chỉ giúp giải thích; không chứng minh điều kiện
nhận dạng ở mức từng biến. Các biến chưa giải thích không được tự động gắn cạnh
riêng. Detailed DAG chỉ chứa các giả thuyết có cơ chế đã nêu; không khẳng định
chúng đúng vì biến có hệ số khác 0.

Initial và final DAG giữ cùng causal edges. Final chỉ bổ sung annotation số biến
đề xuất sau regularization. Không thêm/xóa cạnh từ hệ số hay tương quan.
Code kiểm tra directed cycles trước khi xuất. Các rủi ro: anticipated growth
ảnh hưởng quyết định đầu tư, public/private substitution, lịch sử treatment,
spillovers liên tỉnh, dữ liệu công bố hồi tố và biến bị bỏ sót.
