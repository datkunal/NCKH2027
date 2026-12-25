# Diễn giải kinh tế bộ biến đề xuất

Các cơ chế `PLAUSIBLE` dưới đây là giả thuyết phân tích, chưa có bằng chứng nhân quả xác nhận cho tỉnh Việt Nam. `UNEXPLAINED` được để trống phần cơ chế. Tất cả biến kinh tế đo tại t−1; không có sector model. Hệ số nuisance không phải causal effects.

## lag__sex_ratio
- Định nghĩa: DÂN SỐ (Nghìn người) → Tỷ số giới tính của dân số (Số nam/100 nữ)
- Nguồn: sex_ratio; đơn vị gốc: Số nam/100 nữ.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Population and urbanization.
- Bằng chứng thống kê: EN union in 67% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__birth_rate
- Định nghĩa: DÂN SỐ (Nghìn người) → Tỷ suất sinh thô (‰)
- Nguồn: birth_rate; đơn vị gốc: ‰.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Population and urbanization.
- Bằng chứng thống kê: EN union in 50% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__death_rate
- Định nghĩa: DÂN SỐ (Nghìn người) → Tỷ suất chết thô (‰)
- Nguồn: death_rate; đơn vị gốc: ‰.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Population and urbanization.
- Bằng chứng thống kê: EN union in 67% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__tfr
- Định nghĩa: DÂN SỐ (Nghìn người) → Tổng tỷ suất sinh (Số con/phụ nữ)
- Nguồn: tfr; đơn vị gốc: Số con/phụ nữ.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Population and urbanization.
- Bằng chứng thống kê: EN union in 50% of outer-training fits; final Lasso outcome/treatment=True/False; final EN outcome/treatment=True/False.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__out_migration_rate
- Định nghĩa: DÂN SỐ (Nghìn người) → Tỷ suất xuất cư (‰)
- Nguồn: out_migration_rate; đơn vị gốc: ‰.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Population and urbanization.
- Bằng chứng thống kê: EN union in 50% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__literacy_rate
- Định nghĩa: DÂN SỐ (Nghìn người) → Tỷ lệ dân số từ 15 tuổi trở lên biết chữ (%)
- Nguồn: literacy_rate; đơn vị gốc: %.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Population and urbanization.
- Bằng chứng thống kê: EN union in 67% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__trained_labor_rate
- Định nghĩa: LAO ĐỘNG → Tỷ lệ lao động từ 15 tuổi trở lên đã qua đào tạo (%)
- Nguồn: trained_labor_rate; đơn vị gốc: %.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Labor and employment.
- Bằng chứng thống kê: EN union in 0% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/False. Prespecified potential moderator retained separately from prediction selection.
- Economic reasoning (PLAUSIBLE): Tỷ lệ lao động qua đào tạo đại diện kỹ năng nền; có thể ảnh hưởng thu hút dự án và năng lực sử dụng hạ tầng, nên là potential moderator.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__unemployment_rate
- Định nghĩa: LAO ĐỘNG → Tỷ lệ thất nghiệp trong độ tuổi lao động (%)
- Nguồn: unemployment_rate; đơn vị gốc: %.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Labor and employment.
- Bằng chứng thống kê: EN union in 33% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/True.
- Economic reasoning (PLAUSIBLE): Thất nghiệp nền có thể dẫn đến phân bổ đầu tư hỗ trợ hoạt động kinh tế và đồng thời dự báo phục hồi hoặc suy giảm tiếp diễn.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__grdp_growth_index
- Định nghĩa: CHỈ SỐ PHÁT TRIỂN GRDP THEO GIÁ SO SÁNH 2010 (%)
- Nguồn: grdp_growth_index; đơn vị gốc: %.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Historical economic performance.
- Bằng chứng thống kê: EN union in 67% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=True/True.
- Economic reasoning (PLAUSIBLE): Tăng trưởng thực quá khứ có thể ảnh hưởng phản ứng phân bổ đầu tư và kỳ vọng tăng trưởng; có thể tồn tại mean reversion nhưng chưa kiểm chứng.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__log1p_budget_exp_dev_invest
- Định nghĩa: TÀI CHÍNH, NGÂN HÀNG → Chi ngân sách Nhà nước (Tỷ đồng) → Chi cân đối ngân sách → Chi đầu tư phát triển
- Nguồn: budget_exp_dev_invest; đơn vị gốc: Tỷ đồng.
- Transformation: log1p(value_in_original_units); negative values -> NA; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Fiscal capacity.
- Bằng chứng thống kê: EN union in 0% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/True.
- Economic reasoning (PLAUSIBLE): Chi đầu tư phát triển ngân sách khác với toàn bộ vốn khu vực Nhà nước; giá trị quá khứ có thể phản ánh cam kết dự án và tác động kéo dài.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__log1p_invest_fdi
- Định nghĩa: ĐẦU TƯ → Vốn đầu tư thực hiện trên địa bàn theo giá hiện hành (Tỷ đồng) → Khu vực có vốn đầu tư trực tiếp nước ngoài
- Nguồn: invest_fdi; đơn vị gốc: Tỷ đồng.
- Transformation: log1p(value_in_original_units); negative values -> NA; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Foreign direct investment.
- Bằng chứng thống kê: EN union in 67% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=True/False.
- Economic reasoning (PLAUSIBLE): Vốn FDI thực hiện trước treatment có thể liên quan nhu cầu hạ tầng công và năng lực sản xuất tương lai của địa phương.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__log1p_fdi_projects
- Định nghĩa: ĐẦU TƯ → Đầu tư trực tiếp của nước ngoài → Số dự án được cấp phép (Dự án)
- Nguồn: fdi_projects; đơn vị gốc: Dự án.
- Transformation: log1p(value_in_original_units); negative values -> NA; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Foreign direct investment.
- Bằng chứng thống kê: EN union in 33% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__log1p_firms_new
- Định nghĩa: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Số doanh nghiệp đăng ký thành lập mới (Doanh nghiệp)
- Nguồn: firms_new; đơn vị gốc: Doanh nghiệp.
- Transformation: log1p(value_in_original_units); negative values -> NA; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Enterprise development.
- Bằng chứng thống kê: EN union in 33% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (PLAUSIBLE): Số doanh nghiệp mới quá khứ phản ánh động lực gia nhập; có thể liên quan ưu tiên đầu tư và nguồn tăng trưởng sau đó.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__signedlog_firm_profit
- Định nghĩa: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Một số chỉ tiêu của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh → Lợi nhuận trước thuế của doanh nghiệp (Tỷ đồng)
- Nguồn: firm_profit; đơn vị gốc: Tỷ đồng.
- Transformation: sign(value)*log1p(abs(value)); thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Enterprise development.
- Bằng chứng thống kê: EN union in 17% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__industrial_production_index
- Định nghĩa: CÔNG NGHIỆP → Chỉ số sản xuất công nghiệp (%)
- Nguồn: industrial_production_index; đơn vị gốc: %.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Economic structure.
- Bằng chứng thống kê: EN union in 17% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__log1p_freight
- Định nghĩa: VẬN TẢI → Khối lượng hàng hóa vận chuyển của vận tải địa phương (Nghìn tấn)
- Nguồn: freight; đơn vị gốc: Nghìn tấn.
- Transformation: log1p(value_in_original_units); negative values -> NA; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Infrastructure.
- Bằng chứng thống kê: EN union in 100% of outer-training fits; final Lasso outcome/treatment=True/True; final EN outcome/treatment=True/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__log1p_housing_floor_area
- Định nghĩa: XÂY DỰNG → Diện tích sàn xây dựng nhà ở hoàn thành trong năm phân theo loại nhà (Nghìn m2)
- Nguồn: housing_floor_area; đơn vị gốc: Nghìn m2.
- Transformation: log1p(value_in_original_units); negative values -> NA; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Infrastructure.
- Bằng chứng thống kê: EN union in 67% of outer-training fits; final Lasso outcome/treatment=True/False; final EN outcome/treatment=True/False.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__log1p_fixed_phone_subs
- Định nghĩa: BƯU CHÍNH, VIỄN THÔNG → Số thuê bao cố định (Nghìn thuê bao)
- Nguồn: fixed_phone_subs; đơn vị gốc: Nghìn thuê bao.
- Transformation: log1p(value_in_original_units); negative values -> NA; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Infrastructure.
- Bằng chứng thống kê: EN union in 67% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__vaccination_rate
- Định nghĩa: Y TẾ → Tỷ lệ trẻ em dưới 1 tuổi được tiêm chủng đầy đủ các loại vắc-xin (%)
- Nguồn: vaccination_rate; đơn vị gốc: %.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Human capital and social conditions.
- Bằng chứng thống kê: EN union in 83% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__log1p_grdp_pc
- Định nghĩa: grdp_current/population
- Nguồn: grdp_pc; đơn vị gốc: Triệu đồng/người.
- Transformation: log1p(value_in_original_units); negative values -> NA; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Historical economic performance.
- Bằng chứng thống kê: EN union in 67% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/True.
- Economic reasoning (PLAUSIBLE): GRDP danh nghĩa/người thể hiện mức thu nhập và quy mô giá địa phương; có thể liên quan ưu tiên phân bổ vốn và tăng trưởng, nhưng chịu ảnh hưởng mặt bằng giá.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__log1p_grdp_real_pc
- Định nghĩa: grdp_real/population
- Nguồn: grdp_real_pc; đơn vị gốc: Triệu đồng/người; giá 2010.
- Transformation: log1p(value_in_original_units); negative values -> NA; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Historical economic performance.
- Bằng chứng thống kê: EN union in 50% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/False. Prespecified potential moderator retained separately from prediction selection.
- Economic reasoning (PLAUSIBLE): GRDP thực/người phản ánh mức phát triển nền; phân bổ vốn có thể theo nhu cầu bắt kịp hoặc năng lực hấp thụ, nên không áp đặt dấu tác động.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__grdp_deflator
- Định nghĩa: 100*grdp_current/grdp_real
- Nguồn: grdp_deflator; đơn vị gốc: 2010=100.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Historical economic performance.
- Bằng chứng thống kê: EN union in 100% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (UNEXPLAINED): 
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__urbanization_rate
- Định nghĩa: 100*population_urban/population
- Nguồn: urbanization_rate; đơn vị gốc: %.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Population and urbanization.
- Bằng chứng thống kê: EN union in 17% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/False. Prespecified potential moderator retained separately from prediction selection.
- Economic reasoning (PLAUSIBLE): Tỷ lệ đô thị hóa thể hiện cơ cấu cư trú; nhu cầu hạ tầng đô thị có thể ảnh hưởng phân bổ vốn, còn agglomeration có thể làm hiệu quả vốn khác nhau.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__invest_to_grdp
- Định nghĩa: 100*invest_total/grdp_current
- Nguồn: invest_to_grdp; đơn vị gốc: %.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Investment and capital.
- Bằng chứng thống kê: EN union in 100% of outer-training fits; final Lasso outcome/treatment=True/False; final EN outcome/treatment=True/False. Prespecified potential moderator retained separately from prediction selection.
- Economic reasoning (PLAUSIBLE): Đầu tư/GRDP quá khứ phản ánh cường độ tích lũy vốn; tác động biên của thay đổi cơ cấu đầu tư có thể phụ thuộc cường độ nền.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__budget_rev_domestic_to_grdp
- Định nghĩa: 100*budget_rev_domestic/grdp_current
- Nguồn: budget_rev_domestic_to_grdp; đơn vị gốc: %.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Fiscal capacity.
- Bằng chứng thống kê: EN union in 33% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/True.
- Economic reasoning (PLAUSIBLE): Thu nội địa/GRDP đo cường độ nguồn thu tương đối; có thể ảnh hưởng năng lực tài trợ dự án và chất lượng cung ứng công.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__budget_exp_dev_invest_to_grdp
- Định nghĩa: 100*budget_exp_dev_invest/grdp_current
- Nguồn: budget_exp_dev_invest_to_grdp; đơn vị gốc: %.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Fiscal capacity.
- Bằng chứng thống kê: EN union in 50% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (PLAUSIBLE): Chi đầu tư phát triển/GRDP đo cường độ chi ngân sách quá khứ; có thể phản ánh dự án đang triển khai và carryover sang tăng trưởng.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__students_per_teacher
- Định nghĩa: 1000*students/teachers
- Nguồn: students_per_teacher; đơn vị gốc: Học sinh/giáo viên.
- Transformation: identity; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Human capital and social conditions.
- Bằng chứng thống kê: EN union in 33% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (PLAUSIBLE): Số học sinh/giáo viên phản ánh tải hệ thống giáo dục; có thể liên quan ưu tiên chi và điều kiện nhân lực dài hạn, liên hệ với tăng trưởng một năm còn yếu.
- Nguồn định nghĩa: copied indicators.csv; original 01_build_base.py. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__share_grdp_ind
- Định nghĩa: share_grdp_ind
- Nguồn: grdp_current_ind;grdp_current; đơn vị gốc: %.
- Transformation: 100*grdp_current_ind/grdp_current; denominator>0; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Economic structure.
- Bằng chứng thống kê: EN union in 33% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/False. Prespecified potential moderator retained separately from prediction selection.
- Economic reasoning (PLAUSIBLE): Tỷ trọng công nghiệp quá khứ phản ánh nền sản xuất phụ thuộc hạ tầng và các dự án lớn; là potential moderator có cơ chế hợp lý nhưng chưa xác minh.
- Nguồn định nghĩa: copied indicators.csv; proposed ratio adaptation. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__share_grdp_serv
- Định nghĩa: share_grdp_serv
- Nguồn: grdp_current_serv;grdp_current; đơn vị gốc: %.
- Transformation: 100*grdp_current_serv/grdp_current; denominator>0; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Economic structure.
- Bằng chứng thống kê: EN union in 83% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (PLAUSIBLE): Tỷ trọng dịch vụ quá khứ phản ánh cơ cấu hoạt động và cầu hạ tầng đô thị; có thể liên quan cả phân bổ vốn và triển vọng tăng trưởng.
- Nguồn định nghĩa: copied indicators.csv; proposed ratio adaptation. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__share_employed_ind
- Định nghĩa: share_employed_ind
- Nguồn: employed_ind;employed; đơn vị gốc: %.
- Transformation: 100*employed_ind/employed; denominator>0; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Labor and employment.
- Bằng chứng thống kê: EN union in 83% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (PLAUSIBLE): Tỷ trọng lao động công nghiệp phản ánh chuyên môn hóa sản xuất và nhu cầu hạ tầng; đây là covariate toàn tỉnh, không tạo mô hình theo ngành.
- Nguồn định nghĩa: copied indicators.csv; proposed ratio adaptation. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## lag__state_investment_share
- Định nghĩa: state_investment_share
- Nguồn: invest_state;invest_total; đơn vị gốc: %.
- Transformation: 100*invest_state/invest_total; denominator>0; thời điểm: t-1.
- Vai trò đề xuất: candidate confounder/prognostic; unconfirmed; DAG group: Investment and capital.
- Bằng chứng thống kê: EN union in 100% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True.
- Economic reasoning (PLAUSIBLE): Tỷ trọng Nhà nước năm t−1 đo lịch sử treatment; có thể dự báo tính bền vững cơ cấu vốn và tác động kéo dài của dự án cũ. Điều kiện hóa lịch sử cần được xác nhận với estimand.
- Nguồn định nghĩa: copied indicators.csv; proposed ratio adaptation. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## region_MRD
- Định nghĩa: region_MRD
- Nguồn: region; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: time-invariant.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 33% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/True. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## region_NCC
- Định nghĩa: region_NCC
- Nguồn: region; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: time-invariant.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 17% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/False. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## region_NMM
- Định nghĩa: region_NMM
- Nguồn: region; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: time-invariant.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 83% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## region_RRD
- Định nghĩa: region_RRD
- Nguồn: region; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: time-invariant.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 83% of outer-training fits; final Lasso outcome/treatment=True/False; final EN outcome/treatment=True/False. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## region_SE
- Định nghĩa: region_SE
- Nguồn: region; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: time-invariant.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 50% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/False. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## treatment_year_2017
- Định nghĩa: treatment_year_2017
- Nguồn: year; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: calendar t; known ex ante.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 100% of outer-training fits; final Lasso outcome/treatment=True/False; final EN outcome/treatment=True/False. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## treatment_year_2018
- Định nghĩa: treatment_year_2018
- Nguồn: year; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: calendar t; known ex ante.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 33% of outer-training fits; final Lasso outcome/treatment=False/False; final EN outcome/treatment=False/False. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## treatment_year_2019
- Định nghĩa: treatment_year_2019
- Nguồn: year; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: calendar t; known ex ante.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 100% of outer-training fits; final Lasso outcome/treatment=True/False; final EN outcome/treatment=True/False. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## treatment_year_2020
- Định nghĩa: treatment_year_2020
- Nguồn: year; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: calendar t; known ex ante.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 100% of outer-training fits; final Lasso outcome/treatment=True/True; final EN outcome/treatment=True/True. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## treatment_year_2021
- Định nghĩa: treatment_year_2021
- Nguồn: year; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: calendar t; known ex ante.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 83% of outer-training fits; final Lasso outcome/treatment=True/True; final EN outcome/treatment=True/True. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## treatment_year_2022
- Định nghĩa: treatment_year_2022
- Nguồn: year; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: calendar t; known ex ante.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 100% of outer-training fits; final Lasso outcome/treatment=True/True; final EN outcome/treatment=True/True. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## treatment_year_2023
- Định nghĩa: treatment_year_2023
- Nguồn: year; đơn vị gốc: 0/1.
- Transformation: predefined dummy; CH/2016 reference; thời điểm: calendar t; known ex ante.
- Vai trò đề xuất: design control, not confirmed economic confounder; DAG group: Region and calendar.
- Bằng chứng thống kê: EN union in 100% of outer-training fits; final Lasso outcome/treatment=False/True; final EN outcome/treatment=False/True. Retained by prespecified design, irrespective of coefficients.
- Economic reasoning (NOT_APPLICABLE): 
- Nguồn định nghĩa: prespecified engineering design. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.

## Tổng hợp biến UNEXPLAINED

lag__sex_ratio, lag__birth_rate, lag__death_rate, lag__tfr, lag__out_migration_rate, lag__literacy_rate, lag__log1p_fdi_projects, lag__signedlog_firm_profit, lag__industrial_production_index, lag__log1p_freight, lag__log1p_housing_floor_area, lag__log1p_fixed_phone_subs, lag__vaccination_rate, lag__grdp_deflator

Mọi biến kinh tế vẫn cần causal review; lagging không tự xác nhận adjustment validity. Dữ liệu thu nhập/nghèo thiếu cách năm; median không phục hồi được xu hướng thật.