# Phase 2 economic interpretation
Causal admissibility and protected core remain provisional. Codebook verifies definition; hypothesis is not a proven causal edge.

## lag__log1p_area_total
Definition: TỔNG DIỆN TÍCH ĐẤT TỰ NHIÊN (Nghìn ha). Source: area_total. Unit: Nghìn ha. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Diện tích tự nhiên có thể làm thay đổi chi phí kết nối giao thông và phân bố vốn công; đây chỉ là proxy địa lý, không thay thế chất lượng hạ tầng.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_population
Definition: DÂN SỐ (Nghìn người). Source: population. Unit: Nghìn người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=True/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Quy mô dân số có thể ảnh hưởng nhu cầu phân bổ vốn công; đồng thời đại diện quy mô thị trường và nguồn lao động cho tăng trưởng sau đó.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_population_urban
Definition: DÂN SỐ (Nghìn người) → Phân theo thành thị, nông thôn → Thành thị. Source: population_urban. Unit: Nghìn người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Quy mô dân cư đô thị có thể tác động nhu cầu hạ tầng Nhà nước và mức tập trung hoạt động sản xuất, dịch vụ.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_population_density
Definition: MẬT ĐỘ DÂN SỐ (Người/km2). Source: population_density. Unit: Người/km2. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Mật độ dân số có thể liên quan chi phí cung ứng hạ tầng và ưu tiên đầu tư công; mật độ cũng phản ánh điều kiện tập trung kinh tế.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__sex_ratio
Definition: DÂN SỐ (Nghìn người) → Tỷ số giới tính của dân số (Số nam/100 nữ). Source: sex_ratio. Unit: Số nam/100 nữ. Time: t-1.
Transformation: identity. Role: QUARANTINED; unresolved role or comparability.
Decision: No defensible D/Y mechanism established; demographic proxy may encode omitted composition.. Recommended=False; eligible=False.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__birth_rate
Definition: DÂN SỐ (Nghìn người) → Tỷ suất sinh thô (‰). Source: birth_rate. Unit: ‰. Time: t-1.
Transformation: identity. Role: QUARANTINED; unresolved role or comparability.
Decision: No specific one-year investment-allocation/growth mechanism established.. Recommended=False; eligible=False.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__death_rate
Definition: DÂN SỐ (Nghìn người) → Tỷ suất chết thô (‰). Source: death_rate. Unit: ‰. Time: t-1.
Transformation: identity. Role: QUARANTINED; unresolved role or comparability.
Decision: Health/shock proxy without resolved adjustment role.. Recommended=False; eligible=False.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__tfr
Definition: DÂN SỐ (Nghìn người) → Tổng tỷ suất sinh (Số con/phụ nữ). Source: tfr. Unit: Số con/phụ nữ. Time: t-1.
Transformation: identity. Role: QUARANTINED; unresolved role or comparability.
Decision: Long demographic horizon; short-run adjustment role unresolved.. Recommended=False; eligible=False.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__infant_mortality
Definition: DÂN SỐ (Nghìn người) → Tỷ suất chết của trẻ em dưới một tuổi (Trẻ em dưới 1 tuổi tử vong/1000 trẻ em sinh ra sống). Source: infant_mortality. Unit: Trẻ em dưới 1 tuổi tử vong/1000 trẻ em sinh ra sống. Time: t-1.
Transformation: identity. Role: QUARANTINED; unresolved role or comparability.
Decision: Potential health/service proxy; role not established.. Recommended=False; eligible=False.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__in_migration_rate
Definition: DÂN SỐ (Nghìn người) → Tỷ suất nhập cư (‰). Source: in_migration_rate. Unit: ‰. Time: t-1.
Transformation: identity. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.33; treatment 0.00; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__out_migration_rate
Definition: DÂN SỐ (Nghìn người) → Tỷ suất xuất cư (‰). Source: out_migration_rate. Unit: ‰. Time: t-1.
Transformation: identity. Role: Proxy/prognostic.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.50; pure union 0.50; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Xuất cư là số người rời tỉnh tương đối dân số (‰), không phải net migration. Có thể phản ánh điều kiện việc làm nền và làm thay đổi nguồn lao động; liên hệ với phân bổ đầu tư chỉ là giả thuyết, chưa xác nhận.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__life_expectancy
Definition: DÂN SỐ (Nghìn người) → Tuổi thọ trung bình tính từ lúc sinh (Năm). Source: life_expectancy. Unit: Năm. Time: t-1.
Transformation: identity. Role: QUARANTINED; unresolved role or comparability.
Decision: Slow health proxy with incomplete measurement; short-run role unresolved.. Recommended=False; eligible=False.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__literacy_rate
Definition: DÂN SỐ (Nghìn người) → Tỷ lệ dân số từ 15 tuổi trở lên biết chữ (%). Source: literacy_rate. Unit: %. Time: t-1.
Transformation: identity. Role: Human-capital proxy/prognostic.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.50; pure union 0.50; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tỷ lệ biết chữ của dân số từ 15 tuổi trở lên phản ánh nền kỹ năng cơ bản, khác tỷ lệ lao động qua đào tạo. Có thể liên quan năng lực hấp thụ vốn; không khẳng định quyết định allocation vốn Nhà nước.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_labor_force
Definition: LAO ĐỘNG → Lực lượng lao động từ 15 tuổi trở lên (Nghìn người). Source: labor_force. Unit: Nghìn người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Lực lượng lao động có thể ảnh hưởng địa điểm phân bổ dự án và năng lực mở rộng sản xuất ở năm sau.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_employed
Definition: LAO ĐỘNG → Số lao động có việc làm trong nền kinh tế (Nghìn người). Source: employed. Unit: Nghìn người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Quy mô việc làm phản ánh hoạt động kinh tế nền, có thể liên quan nhu cầu hạ tầng và năng lực tạo thêm sản lượng.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_employed_agri
Definition: LAO ĐỘNG → Phân theo khu vực kinh tế → Nông, lâm nghiệp và thủy sản. Source: employed_agri. Unit: . Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.00; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_employed_ind
Definition: LAO ĐỘNG → Phân theo khu vực kinh tế → Công nghiệp và xây dựng. Source: employed_ind. Unit: . Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_employed_serv
Definition: LAO ĐỘNG → Phân theo khu vực kinh tế → Dịch vụ. Source: employed_serv. Unit: . Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__trained_labor_rate
Definition: LAO ĐỘNG → Tỷ lệ lao động từ 15 tuổi trở lên đã qua đào tạo (%). Source: trained_labor_rate. Unit: %. Time: t-1.
Transformation: identity. Role: ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending; prespecified potential moderator.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=True/False/True. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tỷ lệ lao động qua đào tạo đại diện kỹ năng nền; có thể ảnh hưởng thu hút dự án và năng lực sử dụng hạ tầng, nên là potential moderator.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__unemployment_rate
Definition: LAO ĐỘNG → Tỷ lệ thất nghiệp trong độ tuổi lao động (%). Source: unemployment_rate. Unit: %. Time: t-1.
Transformation: identity. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.17; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Thất nghiệp nền có thể dẫn đến phân bổ đầu tư hỗ trợ hoạt động kinh tế và đồng thời dự báo phục hồi hoặc suy giảm tiếp diễn.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__underemployment_rate
Definition: LAO ĐỘNG → Tỷ lệ thiếu việc làm trong độ tuổi lao động (%). Source: underemployment_rate. Unit: %. Time: t-1.
Transformation: identity. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.00; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_current
Definition: TỔNG SẢN PHẨM TRÊN ĐỊA BÀN (GRDP) → Theo giá hiện hành (Tỷ đồng). Source: grdp_current. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Quy mô sản lượng danh nghĩa có thể liên quan nền thu ngân sách và dự án đầu tư; cần phân biệt quy mô giá với tăng trưởng thực.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_current_agri
Definition: TỔNG SẢN PHẨM TRÊN ĐỊA BÀN (GRDP) → Theo giá hiện hành (Tỷ đồng) → Nông, lâm nghiệp và thủy sản. Source: grdp_current_agri. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_current_ind
Definition: TỔNG SẢN PHẨM TRÊN ĐỊA BÀN (GRDP) → Theo giá hiện hành (Tỷ đồng) → Công nghiệp và xây dựng. Source: grdp_current_ind. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_current_serv
Definition: TỔNG SẢN PHẨM TRÊN ĐỊA BÀN (GRDP) → Theo giá hiện hành (Tỷ đồng) → Dịch vụ. Source: grdp_current_serv. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_current_tax
Definition: TỔNG SẢN PHẨM TRÊN ĐỊA BÀN (GRDP) → Theo giá hiện hành (Tỷ đồng) → Thuế sản phẩm trừ trợ cấp sản phẩm. Source: grdp_current_tax. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: QUARANTINED; unresolved role or comparability.
Decision: Known source convention changes for net taxes in original correction log; comparability unresolved.. Recommended=False; eligible=False.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_real
Definition: TỔNG SẢN PHẨM TRÊN ĐỊA BÀN (GRDP) → Theo giá so sánh 2010 (Tỷ đồng). Source: grdp_real. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Quy mô sản lượng thực quá khứ có thể liên quan khả năng huy động/tiếp nhận vốn và quán tính hoạt động sản xuất.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_real_agri
Definition: TỔNG SẢN PHẨM TRÊN ĐỊA BÀN (GRDP) → Theo giá so sánh 2010 (Tỷ đồng) → Nông, lâm nghiệp và thủy sản. Source: grdp_real_agri. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_real_ind
Definition: TỔNG SẢN PHẨM TRÊN ĐỊA BÀN (GRDP) → Theo giá so sánh 2010 (Tỷ đồng) → Công nghiệp và xây dựng. Source: grdp_real_ind. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_real_serv
Definition: TỔNG SẢN PHẨM TRÊN ĐỊA BÀN (GRDP) → Theo giá so sánh 2010 (Tỷ đồng) → Dịch vụ. Source: grdp_real_serv. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__grdp_growth_index
Definition: CHỈ SỐ PHÁT TRIỂN GRDP THEO GIÁ SO SÁNH 2010 (%). Source: grdp_growth_index. Unit: %. Time: t-1.
Transformation: identity. Role: ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.67; treatment 0.33; pure union 0.67; forced economic/design/moderator=True/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tăng trưởng thực quá khứ có thể ảnh hưởng phản ứng phân bổ đầu tư và kỳ vọng tăng trưởng; có thể tồn tại mean reversion nhưng chưa kiểm chứng.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_budget_rev_domestic
Definition: TÀI CHÍNH, NGÂN HÀNG → Thu ngân sách Nhà nước (Tỷ đồng) → Tổng thu ngân sách Nhà nước → Thu nội địa. Source: budget_rev_domestic. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Thu nội địa quá khứ có thể đại diện năng lực tài khóa cho đầu tư; năng lực này cũng đi cùng nền hoạt động kinh tế và dịch vụ công.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_budget_exp_dev_invest
Definition: TÀI CHÍNH, NGÂN HÀNG → Chi ngân sách Nhà nước (Tỷ đồng) → Chi cân đối ngân sách → Chi đầu tư phát triển. Source: budget_exp_dev_invest. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.17; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Chi đầu tư phát triển ngân sách khác với toàn bộ vốn khu vực Nhà nước; giá trị quá khứ có thể phản ánh cam kết dự án và tác động kéo dài.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_social_ins_members
Definition: BẢO HIỂM → Số người tham gia bảo hiểm (Nghìn người) → Bảo hiểm xã hội. Source: social_ins_members. Unit: Nghìn người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_health_ins_members
Definition: BẢO HIỂM → Số người tham gia bảo hiểm (Nghìn người) → Bảo hiểm y tế. Source: health_ins_members. Unit: Nghìn người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_unemp_ins_members
Definition: BẢO HIỂM → Số người tham gia bảo hiểm (Nghìn người) → Bảo hiểm thất nghiệp. Source: unemp_ins_members. Unit: Nghìn người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_invest_total
Definition: ĐẦU TƯ → Vốn đầu tư thực hiện trên địa bàn theo giá hiện hành (Tỷ đồng). Source: invest_total. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tổng vốn thực hiện quá khứ phản ánh chu kỳ tích lũy vốn; có thể liên quan cơ cấu phân bổ vốn năm hiện tại và tăng trưởng sau đó.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_invest_state
Definition: ĐẦU TƯ → Vốn đầu tư thực hiện trên địa bàn theo giá hiện hành (Tỷ đồng) → Khu vực Nhà nước. Source: invest_state. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.33; treatment 0.00; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Vốn khu vực Nhà nước trước treatment phản ánh lịch sử đầu tư và dự án nhiều năm; kiểm soát lịch sử làm estimand trở thành tác động năm hiện tại có điều kiện.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_invest_nonstate
Definition: ĐẦU TƯ → Vốn đầu tư thực hiện trên địa bàn theo giá hiện hành (Tỷ đồng) → Khu vực ngoài Nhà nước. Source: invest_nonstate. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.00; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Vốn ngoài Nhà nước quá khứ có thể phản ánh hoạt động tư nhân; phân bổ vốn công có thể bổ sung hoặc thay thế vốn này, chưa áp đặt cơ chế hay dấu.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_invest_fdi
Definition: ĐẦU TƯ → Vốn đầu tư thực hiện trên địa bàn theo giá hiện hành (Tỷ đồng) → Khu vực có vốn đầu tư trực tiếp nước ngoài. Source: invest_fdi. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.33; treatment 0.00; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Vốn FDI thực hiện trước treatment có thể liên quan nhu cầu hạ tầng công và năng lực sản xuất tương lai của địa phương.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_fdi_projects
Definition: ĐẦU TƯ → Đầu tư trực tiếp của nước ngoài → Số dự án được cấp phép (Dự án). Source: fdi_projects. Unit: Dự án. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: Investment-demand proxy.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.17; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Số dự án FDI được cấp phép đo dòng dự án được chấp thuận, không phải tổng vốn FDI thực hiện. Có thể phản ánh nhu cầu hạ tầng và triển vọng năng lực sản xuất; lag tránh dùng phản ứng cùng năm với treatment.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__signedlog_fdi_registered_usd
Definition: ĐẦU TƯ → Đầu tư trực tiếp của nước ngoài → Vốn đăng ký (Triệu đô la Mỹ). Source: fdi_registered_usd. Unit: Triệu đô la Mỹ. Time: t-1.
Transformation: sign(value)*log1p(abs(value)). Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.33; treatment 0.33; pure union 0.67; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_firms_new
Definition: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Số doanh nghiệp đăng ký thành lập mới (Doanh nghiệp). Source: firms_new. Unit: Doanh nghiệp. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.50; pure union 0.50; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Số doanh nghiệp mới quá khứ phản ánh động lực gia nhập; có thể liên quan ưu tiên đầu tư và nguồn tăng trưởng sau đó.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_firms_active
Definition: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Một số chỉ tiêu của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh → Số doanh nghiệp đang hoạt động tại thời điểm 31/12 (Doanh nghiệp). Source: firms_active. Unit: Doanh nghiệp. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Số doanh nghiệp hoạt động phản ánh nền sản xuất chính thức; nhu cầu hạ tầng và tiềm năng tăng trưởng có thể cùng phụ thuộc nền doanh nghiệp này.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_firm_workers
Definition: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Một số chỉ tiêu của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh → Tổng số lao động trong các doanh nghiệp (Người). Source: firm_workers. Unit: Người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.33; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_firm_capital
Definition: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Một số chỉ tiêu của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh → Vốn sản xuất kinh doanh bình quân năm của các doanh nghiệp (Tỷ đồng). Source: firm_capital. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_firm_avg_income
Definition: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Một số chỉ tiêu của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh → Thu nhập bình quân một tháng của người lao động trong doanh nghiệp (Nghìn đồng). Source: firm_avg_income. Unit: Nghìn đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__signedlog_firm_profit
Definition: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Một số chỉ tiêu của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh → Lợi nhuận trước thuế của doanh nghiệp (Tỷ đồng). Source: firm_profit. Unit: Tỷ đồng. Time: t-1.
Transformation: sign(value)*log1p(abs(value)). Role: Business-cycle proxy/prognostic.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.17; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tổng lợi nhuận trước thuế của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh, đơn vị tỷ đồng; có thể âm. Signed-log giữ lỗ, phản ánh điều kiện kinh doanh và khả năng tự tài trợ quá khứ; không coi đây là lợi nhuận sau thuế hay causal confounder đã xác nhận.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_coops
Definition: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Một số chỉ tiêu của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh → Số hợp tác xã (HTX). Source: coops. Unit: HTX. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_household_biz
Definition: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Một số chỉ tiêu của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh → Số cơ sở kinh tế cá thể phi nông nghiệp (Cơ sở). Source: household_biz. Unit: Cơ sở. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_household_biz_workers
Definition: DOANH NGHIỆP, HỢP TÁC XÃ VÀ CƠ SỞ KINH TẾ CÁ THỂ PHI NÔNG NGHIỆP → Một số chỉ tiêu của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh → Số lao động trong các cơ sở kinh tế cá thể phi nông nghiệp (Người). Source: household_biz_workers. Unit: Người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.00; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__industrial_production_index
Definition: CÔNG NGHIỆP → Chỉ số sản xuất công nghiệp (%). Source: industrial_production_index. Unit: %. Time: t-1.
Transformation: identity. Role: Historical prognostic/structure proxy.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.17; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Chỉ số sản xuất công nghiệp (%) đo diễn biến sản xuất công nghiệp, không phải tỷ trọng công nghiệp trong GRDP. Có thể dự báo chu kỳ tăng trưởng tổng thể; vai trò allocation đầu tư cần review.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_retail_goods
Definition: THƯƠNG MẠI → Tổng mức bán lẻ hàng hóa và doanh thu dịch vụ tiêu dùng theo giá hiện hành (Tỷ đồng) → Bán lẻ hàng hóa. Source: retail_goods. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_retail_accom_food
Definition: THƯƠNG MẠI → Tổng mức bán lẻ hàng hóa và doanh thu dịch vụ tiêu dùng theo giá hiện hành (Tỷ đồng) → Dịch vụ lưu trú, ăn uống. Source: retail_accom_food. Unit: Tỷ đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.33; treatment 0.00; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_passengers
Definition: VẬN TẢI → Số lượt hành khách vận chuyển của vận tải địa phương (Triệu lượt người). Source: passengers. Unit: Triệu lượt người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_freight
Definition: VẬN TẢI → Khối lượng hàng hóa vận chuyển của vận tải địa phương (Nghìn tấn). Source: freight. Unit: Nghìn tấn. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: Infrastructure/activity proxy.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.67; treatment 0.67; pure union 0.83; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Khối lượng hàng hóa vận chuyển của vận tải địa phương (nghìn tấn), không phải tấn-km hay năng lực đường. Có thể phản ánh hoạt động kinh tế và cầu kết nối; log1p nén quy mô, không biến biến này thành đo lường hạ tầng trực tiếp.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_housing_floor_area
Definition: XÂY DỰNG → Diện tích sàn xây dựng nhà ở hoàn thành trong năm phân theo loại nhà (Nghìn m2). Source: housing_floor_area. Unit: Nghìn m2. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: Construction-cycle proxy.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.50; treatment 0.33; pure union 0.67; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Diện tích sàn xây dựng nhà ở hoàn thành trong năm (nghìn m²), không phải tồn kho nhà ở hoặc diện tích/người. Lag phản ánh chu kỳ xây dựng và hoạt động liên quan; cơ chế allocation chỉ là giả thuyết.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_fishery_output
Definition: THỦY SẢN → Sản lượng thủy sản (Tấn). Source: fishery_output. Unit: Tấn. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_timber_output
Definition: LÂM NGHIỆP → Sản lượng gỗ khai thác (Nghìn m3). Source: timber_output. Unit: Nghìn m3. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.00; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_fixed_phone_subs
Definition: BƯU CHÍNH, VIỄN THÔNG → Số thuê bao cố định (Nghìn thuê bao). Source: fixed_phone_subs. Unit: Nghìn thuê bao. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: QUARANTINED; unresolved role or comparability.
Decision: Legacy technology proxy strongly dependent on adoption/time; allocation role unresolved.. Recommended=False; eligible=False.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_mobile_subs
Definition: BƯU CHÍNH, VIỄN THÔNG → Số thuê bao di động (Nghìn thuê bao). Source: mobile_subs. Unit: Nghìn thuê bao. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.33; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_internet_subs
Definition: BƯU CHÍNH, VIỄN THÔNG → Số thuê bao internet (Nghìn thuê bao). Source: internet_subs. Unit: Nghìn thuê bao. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.00; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_preschool_students
Definition: GIÁO DỤC → Giáo dục mầm non → Số học sinh (Nghìn học sinh). Source: preschool_students. Unit: Nghìn học sinh. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_schools
Definition: GIÁO DỤC → Giáo dục phổ thông → Số trường (Trường). Source: schools. Unit: Trường. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_classes
Definition: GIÁO DỤC → Giáo dục phổ thông → Số lớp học (Lớp). Source: classes. Unit: Lớp. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_teachers
Definition: GIÁO DỤC → Giáo dục phổ thông → Số giáo viên (Người). Source: teachers. Unit: Người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_students
Definition: GIÁO DỤC → Giáo dục phổ thông → Số học sinh (Nghìn học sinh). Source: students. Unit: Nghìn học sinh. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_hospitals
Definition: Y TẾ → Cơ sở khám chữa bệnh (Cơ sở) → Bệnh viện. Source: hospitals. Unit: Cơ sở. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_hospital_beds
Definition: Y TẾ → Giường bệnh (Giường). Source: hospital_beds. Unit: Giường. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_doctors
Definition: Y TẾ → Nhân lực ngành y (Người) → Bác sĩ. Source: doctors. Unit: Người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__doctors_per_10k
Definition: Y TẾ → Bác sĩ bình quân 1 vạn dân (Người). Source: doctors_per_10k. Unit: Người. Time: t-1.
Transformation: identity. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.33; pure union 0.50; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__beds_per_10k
Definition: Y TẾ → Giường bệnh bình quân 1 vạn dân (Giường). Source: beds_per_10k. Unit: Giường. Time: t-1.
Transformation: identity. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.33; treatment 0.00; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__vaccination_rate
Definition: Y TẾ → Tỷ lệ trẻ em dưới 1 tuổi được tiêm chủng đầy đủ các loại vắc-xin (%). Source: vaccination_rate. Unit: %. Time: t-1.
Transformation: identity. Role: QUARANTINED; unresolved role or comparability.
Decision: Child health service coverage is not contemporaneous productive human capital; role unresolved.. Recommended=False; eligible=False.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_income_per_capita_month
Definition: MỨC SỐNG DÂN CƯ → Thu nhập bình quân đầu người một tháng theo giá hiện hành (Nghìn đồng). Source: income_per_capita_month. Unit: Nghìn đồng. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Thu nhập dân cư quá khứ phản ánh điều kiện sống và cầu nội địa, có thể liên quan ưu tiên đầu tư và tăng trưởng; đây không phải GRDP/người.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__poverty_rate
Definition: MỨC SỐNG DÂN CƯ → Tỷ lệ hộ nghèo (%). Source: poverty_rate. Unit: %. Time: t-1.
Transformation: identity. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tỷ lệ nghèo có thể liên quan phân bổ vốn hỗ trợ địa phương và ràng buộc nguồn lực tăng trưởng; thiếu dữ liệu theo năm cần xem xét nghiêm túc.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_pc
Definition: grdp_current/population. Source: grdp_pc. Unit: Triệu đồng/người. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.17; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: GRDP danh nghĩa/người thể hiện mức thu nhập và quy mô giá địa phương; có thể liên quan ưu tiên phân bổ vốn và tăng trưởng, nhưng chịu ảnh hưởng mặt bằng giá.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_grdp_real_pc
Definition: grdp_real/population. Source: grdp_real_pc. Unit: Triệu đồng/người; giá 2010. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending; prespecified potential moderator.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.00; pure union 0.17; forced economic/design/moderator=True/False/True. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: GRDP thực/người phản ánh mức phát triển nền; phân bổ vốn có thể theo nhu cầu bắt kịp hoặc năng lực hấp thụ, nên không áp đặt dấu tác động.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__log1p_labor_productivity
Definition: grdp_real/employed. Source: labor_productivity. Unit: Triệu đồng/người; giá 2010. Time: t-1.
Transformation: log1p(value_in_original_units); negative values -> NA. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.50; treatment 0.00; pure union 0.50; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Năng suất lao động nền có thể liên quan khả năng hấp thụ vốn và lợi ích tăng trưởng của đầu tư; không diễn giải hệ số nuisance thành causal effect.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__grdp_deflator
Definition: 100*grdp_current/grdp_real. Source: grdp_deflator. Unit: 2010=100. Time: t-1.
Transformation: identity. Role: Price/composition proxy.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 1.00; pure union 1.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: 100×GRDP giá hiện hành/GRDP giá so sánh 2010 là deflator hàm ý, không phải CPI. Có thể phản ánh biến động giá và cơ cấu sản xuất liên quan đầu tư danh nghĩa và tăng trưởng thực; giữ dưới dạng index, không diễn giải như tác động giá nhân quả.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__urbanization_rate
Definition: 100*population_urban/population. Source: urbanization_rate. Unit: %. Time: t-1.
Transformation: identity. Role: ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending; prespecified potential moderator.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.33; treatment 0.17; pure union 0.50; forced economic/design/moderator=True/False/True. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tỷ lệ đô thị hóa thể hiện cơ cấu cư trú; nhu cầu hạ tầng đô thị có thể ảnh hưởng phân bổ vốn, còn agglomeration có thể làm hiệu quả vốn khác nhau.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__invest_to_grdp
Definition: 100*invest_total/grdp_current. Source: invest_to_grdp. Unit: %. Time: t-1.
Transformation: identity. Role: ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending; prespecified potential moderator.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 1.00; treatment 0.00; pure union 1.00; forced economic/design/moderator=True/False/True. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Đầu tư/GRDP quá khứ phản ánh cường độ tích lũy vốn; tác động biên của thay đổi cơ cấu đầu tư có thể phụ thuộc cường độ nền.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__invest_fdi_to_grdp
Definition: 100*invest_fdi/grdp_current. Source: invest_fdi_to_grdp. Unit: %. Time: t-1.
Transformation: identity. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.33; treatment 0.00; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: FDI thực hiện/GRDP biểu thị cường độ vốn FDI nền, có thể liên quan cầu hạ tầng và mức tiếp xúc chuỗi sản xuất quốc tế.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__budget_rev_domestic_to_grdp
Definition: 100*budget_rev_domestic/grdp_current. Source: budget_rev_domestic_to_grdp. Unit: %. Time: t-1.
Transformation: identity. Role: ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.33; pure union 0.33; forced economic/design/moderator=True/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Thu nội địa/GRDP đo cường độ nguồn thu tương đối; có thể ảnh hưởng năng lực tài trợ dự án và chất lượng cung ứng công.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__budget_exp_dev_invest_to_grdp
Definition: 100*budget_exp_dev_invest/grdp_current. Source: budget_exp_dev_invest_to_grdp. Unit: %. Time: t-1.
Transformation: identity. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.67; pure union 0.67; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Chi đầu tư phát triển/GRDP đo cường độ chi ngân sách quá khứ; có thể phản ánh dự án đang triển khai và carryover sang tăng trưởng.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__internet_per_100
Definition: 100*internet_subs/population. Source: internet_per_100. Unit: Thuê bao/100 dân. Time: t-1.
Transformation: identity. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.17; pure union 0.33; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Mật độ thuê bao internet đại diện một phần hạ tầng số; có thể liên quan nhu cầu nâng cấp mạng và điều kiện khai thác vốn, nhưng không đo chất lượng kết nối.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__students_per_teacher
Definition: 1000*students/teachers. Source: students_per_teacher. Unit: Học sinh/giáo viên. Time: t-1.
Transformation: identity. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.17; pure union 0.17; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Số học sinh/giáo viên phản ánh tải hệ thống giáo dục; có thể liên quan ưu tiên chi và điều kiện nhân lực dài hạn, liên hệ với tăng trưởng một năm còn yếu.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__grdp_real_growth
Definition: 100*(grdp_real_t/grdp_real_t_minus_1-1). Source: grdp_real_growth. Unit: %. Time: t-1.
Transformation: identity. Role: QUARANTINED; unresolved role or comparability.
Decision: Growth from levels has verified numerical discrepancies; use official historical growth index instead.. Recommended=False; eligible=False.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [UNEXPLAINED]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__share_grdp_agri
Definition: share_grdp_agri. Source: grdp_current_agri;grdp_current. Unit: %. Time: t-1.
Transformation: 100*grdp_current_agri/grdp_current; denominator>0. Role: ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.00; pure union 0.17; forced economic/design/moderator=True/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tỷ trọng nông nghiệp quá khứ phản ánh cơ cấu sản xuất và mức tiếp xúc thời tiết; nhu cầu đầu tư công và triển vọng tăng trưởng có thể khác theo cơ cấu này.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__share_grdp_ind
Definition: share_grdp_ind. Source: grdp_current_ind;grdp_current. Unit: %. Time: t-1.
Transformation: 100*grdp_current_ind/grdp_current; denominator>0. Role: ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending; prespecified potential moderator.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.33; pure union 0.33; forced economic/design/moderator=True/False/True. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tỷ trọng công nghiệp quá khứ phản ánh nền sản xuất phụ thuộc hạ tầng và các dự án lớn; là potential moderator có cơ chế hợp lý nhưng chưa xác minh.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__share_grdp_serv
Definition: share_grdp_serv. Source: grdp_current_serv;grdp_current. Unit: %. Time: t-1.
Transformation: 100*grdp_current_serv/grdp_current; denominator>0. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.83; pure union 0.83; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tỷ trọng dịch vụ quá khứ phản ánh cơ cấu hoạt động và cầu hạ tầng đô thị; có thể liên quan cả phân bổ vốn và triển vọng tăng trưởng.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__share_employed_agri
Definition: share_employed_agri. Source: employed_agri;employed. Unit: %. Time: t-1.
Transformation: 100*employed_agri/employed; denominator>0. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tỷ trọng lao động nông nghiệp phản ánh khả năng chuyển dịch lao động; có thể liên quan nhu cầu kết nối và nguồn tăng trưởng từ tái phân bổ.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__share_employed_ind
Definition: share_employed_ind. Source: employed_ind;employed. Unit: %. Time: t-1.
Transformation: 100*employed_ind/employed; denominator>0. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.33; treatment 0.17; pure union 0.50; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tỷ trọng lao động công nghiệp phản ánh chuyên môn hóa sản xuất và nhu cầu hạ tầng; đây là covariate toàn tỉnh, không tạo mô hình theo ngành.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__state_investment_share
Definition: state_investment_share. Source: invest_state;invest_total. Unit: %. Time: t-1.
Transformation: 100*invest_state/invest_total; denominator>0. Role: ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending; treatment history.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.17; treatment 1.00; pure union 1.00; forced economic/design/moderator=True/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Tỷ trọng Nhà nước năm t−1 đo lịch sử treatment; có thể dự báo tính bền vững cơ cấu vốn và tác động kéo dài của dự án cũ. Điều kiện hóa lịch sử cần được xác nhận với estimand.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## region_MRD
Definition: region_MRD. Source: region. Unit: 0/1. Time: time-invariant.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.50; pure union 0.50; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## region_NCC
Definition: region_NCC. Source: region. Unit: 0/1. Time: time-invariant.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.17; treatment 0.00; pure union 0.17; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## region_NMM
Definition: region_NMM. Source: region. Unit: 0/1. Time: time-invariant.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.83; pure union 0.83; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## region_RRD
Definition: region_RRD. Source: region. Unit: 0/1. Time: time-invariant.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.83; treatment 0.17; pure union 0.83; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## region_SE
Definition: region_SE. Source: region. Unit: 0/1. Time: time-invariant.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.33; treatment 0.00; pure union 0.33; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## treatment_year_2017
Definition: treatment_year_2017. Source: year. Unit: 0/1. Time: calendar t; known ex ante.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.67; treatment 0.17; pure union 0.67; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## treatment_year_2018
Definition: treatment_year_2018. Source: year. Unit: 0/1. Time: calendar t; known ex ante.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.17; pure union 0.17; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## treatment_year_2019
Definition: treatment_year_2019. Source: year. Unit: 0/1. Time: calendar t; known ex ante.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 1.00; treatment 0.17; pure union 1.00; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## treatment_year_2020
Definition: treatment_year_2020. Source: year. Unit: 0/1. Time: calendar t; known ex ante.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 1.00; treatment 1.00; pure union 1.00; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## treatment_year_2021
Definition: treatment_year_2021. Source: year. Unit: 0/1. Time: calendar t; known ex ante.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.83; treatment 0.50; pure union 1.00; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## treatment_year_2022
Definition: treatment_year_2022. Source: year. Unit: 0/1. Time: calendar t; known ex ante.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.83; treatment 0.50; pure union 1.00; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## treatment_year_2023
Definition: treatment_year_2023. Source: year. Unit: 0/1. Time: calendar t; known ex ante.
Transformation: predefined dummy; CH/2016 reference. Role: MANDATORY_DESIGN_CONTROL.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=True; eligible=True.
Statistics: Outcome frequency 0.00; treatment 1.00; pure union 1.00; forced economic/design/moderator=False/True/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [NOT_APPLICABLE]: 
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## lag__agricultural_land_share
Definition: Tỷ trọng đất nông nghiệp trong tổng diện tích tự nhiên. Source: CT0009;CT0008. Unit: %. Time: t-1.
Transformation: 100*agricultural_land/area_total; same nghin-ha units. Role: candidate adjustment/prognostic; provisional.
Decision: Retained as lagged candidate under stated assumptions; no causal sufficiency certification. Recommended=False; eligible=True.
Statistics: Outcome frequency 0.00; treatment 0.00; pure union 0.00; forced economic/design/moderator=False/False/False. Selection coefficients are nuisance associations, not causal effects.
Economic reasoning [PLAUSIBLE]: Cơ cấu đất nền có thể liên quan nhu cầu hạ tầng nông nghiệp và mức tiếp xúc sản xuất nông nghiệp; đây là endowment proxy, chưa xác nhận sufficiency cho confounding.
Evidence boundary: Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.

## Recommended UNEXPLAINED
None.
## All remaining UNEXPLAINED
lag__sex_ratio; lag__birth_rate; lag__death_rate; lag__tfr; lag__infant_mortality; lag__in_migration_rate; lag__life_expectancy; lag__log1p_employed_agri; lag__log1p_employed_ind; lag__log1p_employed_serv; lag__underemployment_rate; lag__log1p_grdp_current_agri; lag__log1p_grdp_current_ind; lag__log1p_grdp_current_serv; lag__log1p_grdp_current_tax; lag__log1p_grdp_real_agri; lag__log1p_grdp_real_ind; lag__log1p_grdp_real_serv; lag__log1p_social_ins_members; lag__log1p_health_ins_members; lag__log1p_unemp_ins_members; lag__signedlog_fdi_registered_usd; lag__log1p_firm_workers; lag__log1p_firm_capital; lag__log1p_firm_avg_income; lag__log1p_coops; lag__log1p_household_biz; lag__log1p_household_biz_workers; lag__log1p_retail_goods; lag__log1p_retail_accom_food; lag__log1p_passengers; lag__log1p_fishery_output; lag__log1p_timber_output; lag__log1p_fixed_phone_subs; lag__log1p_mobile_subs; lag__log1p_internet_subs; lag__log1p_preschool_students; lag__log1p_schools; lag__log1p_classes; lag__log1p_teachers; lag__log1p_students; lag__log1p_hospitals; lag__log1p_hospital_beds; lag__log1p_doctors; lag__doctors_per_10k; lag__beds_per_10k; lag__vaccination_rate; lag__grdp_real_growth