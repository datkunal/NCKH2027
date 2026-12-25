"""Consolidate executed Phase 1 and 2 evidence into one editable final report.

This only reads experimental artifacts; it never refits or selects a model.
"""
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / 'feature_engineering'
PHASE1 = PROJECT / 'outputs/regularization_feature_engineering'
PHASE2 = PROJECT / 'outputs/regularization_feature_engineering_phase2'
REPORTS = ROOT / 'reports'


def esc(value):
    mapping = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$',
               '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}',
               '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'}
    return ''.join(mapping.get(c, c) for c in str(value))


def table(frame, caption):
    lines = [r'\begin{table}[htbp]\centering\small',
             r'\caption{' + caption + '}',
             r'\resizebox{\linewidth}{!}{\begin{tabular}{' + 'l' * len(frame.columns) + '}',
             r'\toprule', ' & '.join(esc(c) for c in frame.columns) + r' \\ \midrule']
    for row in frame.itertuples(index=False, name=None):
        values = ['NA' if pd.isna(x) else f'{x:.4f}' if isinstance(x, float) else esc(x) for x in row]
        lines.append(' & '.join(values) + r' \\')
    return '\n'.join(lines + [r'\bottomrule\end{tabular}}', r'\end{table}'])


def uniform_table_typography(source):
    """Wrap columns at 10 pt instead of scaling text to fill the page width."""
    headings = {
        'method': 'Method', 'task': 'Task', 'model': 'Model',
        r'feature\_set': 'Features', r'Final\_p': 'Final p',
        r'pure\_jaccard': r'\shortstack[l]{Pure\\Jaccard}',
        r'pure\_unforced\_jaccard': r'\shortstack[l]{Unforced\\Jaccard}',
        r'mean\_selected': r'\shortstack[l]{Mean\\selected}',
        'Phase 1 final': r'\shortstack[l]{Phase 1\\final p}',
        'Phase 1 mean p': r'\shortstack[l]{Phase 1\\mean p}',
        'Phase 2 final': r'\shortstack[l]{Phase 2\\final p}',
        'Phase 2 mean p': r'\shortstack[l]{Phase 2\\mean p}',
        'Slope seed 1': r'\shortstack[l]{Slope\\seed 1}',
        'Slope seed 2': r'\shortstack[l]{Slope\\seed 2}',
        'Residual SD D': r'\shortstack[l]{Residual\\SD D}',
        r'DML lasso \%': r'\shortstack[l]{DML Lasso\\(\%)}',
        r'DML elastic\_net \%': r'\shortstack[l]{DML EN\\(\%)}',
        r'CF lasso \%': r'\shortstack[l]{CF Lasso\\(\%)}',
        r'CF elastic\_net \%': r'\shortstack[l]{CF EN\\(\%)}',
        'seed': 'Seed',
        r'original\_calibration': r'\shortstack[l]{Calibration\\gốc}',
        r'original\_se': r'\shortstack[l]{SE\\gốc}',
        r'within\_fold\_calibration': r'\shortstack[l]{Calibration\\within-fold}',
        r'within\_fold\_se': r'\shortstack[l]{SE\\within-fold}',
    }

    def replace(block):
        text = block.group(0)
        match = re.search(r'\\resizebox\{\\linewidth\}\{!\}\{\\begin\{tabular\}\{[^}]+\}\s*\\toprule\s*(.*?)\\\\ \\midrule\s*(.*?)\\bottomrule\\end\{tabular\}\}', text, re.S)
        assert match, 'Unexpected report table structure'
        header = [cell.strip() for cell in match.group(1).split('&')]
        n = len(header)
        weights = [1.0] * n
        if n == 7:
            weights = [.6, .7, 1.3, 1, 1.1, 1.1, 1.2]
        elif header[0] == 'Scenario':
            weights = [1.75, .45, .95, .95, .95, .95]
        elif header[0] == 'seed':
            weights = [.95, 1.25, .95, .9, 1.05, .9]
        elif n == 3:
            weights = [1.2, .9, .9]
        assert abs(sum(weights) - n) < 1e-9
        spec = '@{}' + ''.join(
            r'>{\hsize=' + str(weight) + r'\hsize\linewidth=\hsize\raggedright\arraybackslash}X'
            for weight in weights) + '@{}'
        rows = []
        for row in re.split(r'\\\\\s*', match.group(2).strip()):
            if not row.strip():
                continue
            cells = [cell.strip() for cell in row.split('&')]
            assert len(cells) == n
            for i, label in enumerate(header):
                if label in {'n', 'seed', r'Final\_p', 'Phase 1 final', 'Phase 2 final'}:
                    cells[i] = re.sub(r'^(\d+)\.0000$', r'\1', cells[i])
                if label == 'Scenario':
                    cells[i] = r'\path{' + cells[i].replace(r'\_', '_') + '}'
            rows.append(' & '.join(cells) + r' \\')
        replacement = (r'\setlength{\tabcolsep}{4pt}' + '\n' +
                       r'\begin{tabularx}{\linewidth}{' + spec + '}\n' + r'\toprule' + '\n' +
                       ' & '.join(headings.get(label, label) for label in header) + r' \\ \midrule' + '\n' +
                       '\n'.join(rows) + '\n' + r'\bottomrule\end{tabularx}')
        text = text[:match.start()] + replacement + text[match.end():]
        return text.replace(r'\centering\small', r'\centering\fontsize{10}{12}\selectfont', 1)

    source = re.sub(r'\\begin\{table\}.*?\\end\{table\}', replace, source, flags=re.S)
    source = re.sub(r'\\begin\{longtable\}.*?\\end\{longtable\}',
                    lambda match: r'\begingroup\fontsize{10}{12}\selectfont' + '\n' + match.group(0) + '\n' + r'\endgroup',
                    source, flags=re.S)
    assert r'\resizebox{\linewidth}{!}{\begin{tabular}' not in source
    return source


def economic_table(features):
    rows = features[(features.method == 'lasso') & features.recommended &
                    ~features.feature_name.str.startswith(('region_', 'treatment_year_'))]
    assert len(rows) == 21
    lines = [r'\begingroup\small',
             r'\begin{longtable}{@{}>{\raggedright\arraybackslash}p{.26\linewidth}>{\raggedright\arraybackslash}p{.45\linewidth}>{\raggedright\arraybackslash}p{.23\linewidth}@{}}',
             r'\caption{Diễn giải từng biến kinh tế trong Lasso final refit. Mọi biến đo ở $t-1$; cơ chế đều là PLAUSIBLE, chưa xác minh causal edge.}\\',
             r'\toprule Biến, phép biến đổi và đơn vị & Định nghĩa và cơ chế kinh tế giả định & Bằng chứng lựa chọn thuần \\ \midrule\endfirsthead',
             r'\toprule Biến, phép biến đổi và đơn vị & Định nghĩa và cơ chế kinh tế giả định & Bằng chứng lựa chọn thuần \\ \midrule\endhead']
    for row in rows.itertuples():
        name = row.feature_name.removeprefix('lag__')
        transform = 'log1p; âm → NA' if name.startswith('log1p_') else 'ratio' if row.source_formula != 'identity' else 'identity'
        first = r'\path{' + name + '}. ' + esc(transform + '; ' + row.unit) + '.'
        definition = esc(row.definition.replace(' → ', '; ')) + '. ' + esc(row.economic_reasoning)
        evidence = (r'$f_Y=%.2f$, $f_D=%.2f$, $f_{Y\cup D}=%.2f$.' %
                    (row.outcome_frequency, row.treatment_frequency, row.pure_union_frequency))
        if row.mandatory_economic_assumed:
            evidence += ' Protected economic core (giả định).'
        if row.prespecified_moderator:
            evidence += ' Potential moderator.'
        evidence += ' ' + esc(row.economic_reasoning_status) + '.'
        lines.append(first + ' & ' + definition + ' & ' + evidence + r' \\ \addlinespace[5pt]')
    return '\n'.join(lines + [r'\bottomrule\end{longtable}\endgroup'])


def main():
    REPORTS.mkdir(exist_ok=True)
    logs = REPORTS / 'logs'
    logs.mkdir(exist_ok=True)
    original = (PHASE2 / 'feature_engineering_report_v2.tex').read_text()
    source = original
    source = source.replace(r'\title{Regularization-based Feature Engineering\\và đánh giá nhân quả thăm dò}',
                            r'\title{Báo cáo tổng hợp cuối cùng\\Regularization-based Feature Engineering\\và đánh giá nhân quả thăm dò}')
    source = re.sub(r'\\noindent Nhánh:.*?\n\n\\section\{Bài toán và mục tiêu\}',
                    lambda m: INTRO + '\n\n' + r'\section{Bài toán và mục tiêu}', source, count=1, flags=re.S)

    def before_section(title, content):
        nonlocal source
        anchor = r'\section{' + title + '}'
        assert source.count(anchor) == 1, title
        source = source.replace(anchor, content + '\n\n' + anchor)

    before_section('Đặc điểm và chất lượng dữ liệu', OVERVIEW)
    before_section('Treatment và outcome', AUDIT_HISTORY)
    before_section('Cơ sở phương pháp', ALIGNMENT_HISTORY)
    before_section('Initial DAG và giả định', METHOD_HISTORY)

    old = pd.read_csv(PHASE1 / 'experiment_comparison.csv')
    new = pd.read_csv(PHASE2 / 'experiment_comparison.csv')
    counts = pd.read_csv(PHASE1 / 'feature_engineering_metrics.csv')
    phase2_sets = json.loads((PHASE2 / 'frozen_handoff.json').read_text())['feature_sets']
    count_table = counts[['feature_set', 'final_refit_n_features', 'mean_outer_n_features']].copy()
    count_table['Phase 2 final'] = count_table.feature_set.map(lambda x: len(phase2_sets[x]))
    count_table['Phase 2 mean p'] = count_table.feature_set.map(new[new.model.eq('DML')].set_index('feature_set').mean_p)
    count_table.columns = ['Features', 'Phase 1 final', 'Phase 1 mean p', 'Phase 2 final', 'Phase 2 mean p']
    before_section('Baseline DML', SELECTION_HISTORY + table(count_table,
        'Quy mô bộ biến qua hai giai đoạn. Final refit dùng toàn mẫu cho bàn giao; mean p là trung bình inputs của các outer fits dùng để đánh giá.'))

    history = old[['experiment', 'model', 'feature_set', 'mean_outer_n_features',
                   'mean_outcome_rmse', 'mean_treatment_rmse', 'mean_reference_r_loss']].copy()
    history['model'] = history.model.replace({'Causal Forest': 'CF'})
    history.columns = ['Exp.', 'Model', 'Features', 'Mean p', 'RMSE Y', 'RMSE D', 'R-loss']
    effects = old[['experiment', 'estimate_primary_seed', 'standard_error_primary_seed',
                   'ci_low_primary_seed', 'ci_high_primary_seed', 'estimate_second_seed']].copy()
    effects.columns = ['Exp.', 'Slope seed 1', 'SE', 'CI low', 'CI high', 'Slope seed 2']
    anchor = r'\section{Kết quả thực nghiệm}'
    source = source.replace(anchor, anchor + '\n' +
        r'\subsection*{Kết quả gốc Phase 1 (v1)}' + '\n' +
        table(history, 'Toàn bộ E1--E6 Phase 1, trung bình hai seed. Reference residuals riêng của Phase 1; không so raw loss trực tiếp với Phase 2.') + '\n' +
        table(effects, 'Slopes Phase 1, SE/CI cụm tỉnh tại seed 1. CF SE/CI là NA vì chưa có inference phù hợp với panel.') + '\n' +
        PHASE1_FINDINGS + '\n' + r'\subsection*{Kết quả sau causal review Phase 2 (v2)}' + '\n')
    before_section('So sánh bộ đặc trưng', COMMON_REFERENCE_FINDINGS)

    feature_results = pd.read_csv(PHASE2 / 'feature_selection_results.csv')
    before_section('Final DAG và adjustment discussion', ECONOMIC_HISTORY + economic_table(feature_results))
    before_section('Hạn chế và điểm cần xác nhận', DAG_HISTORY)
    before_section('Tài liệu tham khảo', HANDOVER)

    prefix = Path(os.path.relpath(PHASE2, REPORTS)).as_posix()
    source = source.replace('{figures/', '{' + prefix + '/figures/').replace('{dag/', '{' + prefix + '/dag/')
    source = source.replace('Nguồn thực nghiệm: outputs Phase 2 cùng execution logs, source SHA-256 và frozen configs.',
                            'Nguồn thực nghiệm: outputs Phase 1 và Phase 2 cùng execution logs, source SHA-256 và frozen configs. Báo cáo tổng hợp chỉ đọc các kết quả đã chạy, không fit lại models.')
    source = uniform_table_typography(source)
    tex = REPORTS / 'feature_engineering_report_final.tex'
    tex.write_text(source)
    assert len(re.findall(r'\\section\{', source)) == 18
    assert '@@' not in source
    for passno in [1, 2]:
        result = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', tex.name],
                                cwd=REPORTS, text=True, capture_output=True)
        (logs / f'final_xelatex_pass{passno}.log').write_text(result.stdout + '\n' + result.stderr)
        if result.returncode:
            raise RuntimeError(f'Final report compile failed; inspect reports/logs/final_xelatex_pass{passno}.log')
    manifest = dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    inputs={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                            for folder in [PHASE1, PHASE2] for p in folder.rglob('*')
                            if p.is_file() and p.suffix in {'.csv', '.json', '.tex', '.png'}},
                    report_sha256=hashlib.sha256((REPORTS / 'feature_engineering_report_final.pdf').read_bytes()).hexdigest(),
                    equations=source.count(r'\begin{equation}'), sections=18,
                    model_refits_performed=False)
    (REPORTS / 'final_report_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    for suffix in ['aux', 'out', 'log']:
        (REPORTS / f'feature_engineering_report_final.{suffix}').unlink(missing_ok=True)
    print('Final report compiled; all Phase 1/2 experiment artifacts were read-only.')


INTRO = r'''\noindent Nhánh: \texttt{regularization}. Báo cáo final tổng hợp toàn bộ công việc đã thực thi trong Phase 1 (v1) và Phase 2 (v2), từ dữ liệu đã clean đến bộ biến bàn giao cho Causal Forest. Kết quả từng giai đoạn được dán nhãn riêng; đây không phải nghiên cứu mới hoặc một lần chạy mô hình mới.

\noindent Báo cáo giữ cấu trúc 18 mục, formal LaTeX typography, công thức đánh số, bảng/hình và các đoạn \textbf{Giải thích}, \textbf{Lưu ý}, \textbf{Công việc tiếp theo}. Phase 1 xây baseline; Phase 2 rà soát causal/economic roles, hoàn thiện validation và sensitivities. Source v2 được kế thừa để giữ mức giải thích. Báo cáo v1 tham chiếu và toàn bộ dữ liệu gốc, artifacts Phase 1 được bảo toàn bằng SHA-256.

\noindent Kết luận bàn giao: Lasso 33 inputs là phương án gọn \emph{provisional}; Full 94 và Elastic Net 34 là alternatives. Full có primary R-loss thấp nhất; temporal CF sensitivity chưa ủng hộ một bộ giảm chiều thắng ổn định. DML CI chứa 0, CF calibration âm và causal assumptions chưa được mentor phê duyệt. ``Final'' chỉ bản tổng hợp kỹ thuật cuối phiên, không có nghĩa causal identification đã hoàn tất.'''

OVERVIEW = r'''\subsection*{Phạm vi công việc đã hoàn thành qua v1 và v2}
Phase 1 đã sao chép dữ liệu clean sang workspace riêng, audit panel, xây data dictionary/ledger, ghép $X(t-1),D(t),Y(t+1)$, thiết lập initial/final proposed DAG, chạy Lasso-CV và Elastic Net-CV cho hai nuisance tasks, rồi đánh giá sáu E1--E6 bằng DML và CF. Đã xuất engineered datasets, coefficients/hyperparameters, fold assignments, OOF predictions, interpretation và báo cáo. Elastic Net 43 inputs khi đó là đề xuất provisional, không được coi như kết quả cần bảo vệ.

Phase 2 đã xác minh lại định nghĩa treatment/outcome, rà soát toàn bộ candidate universe và 14 biến UNEXPLAINED cũ, thêm một land-use ratio, quarantine mười candidates, xác định protected economic core theo giả định và giữ design controls. Toàn bộ Full/Lasso/Elastic Net được chạy lại trên cùng universe mới và cùng primary sample. Các bước bổ sung gồm pure selection stability, paired bootstrap, kết quả theo seed/fold, sáu sensitivities, overlap diagnostics, điều tra calibration và detailed DAG.

Báo cáo này tập hợp cả kết quả thuận lợi và bất lợi, cùng trạng thái các việc còn cần xác nhận. Không chia outcome hoặc models theo ngành; không phát triển penalty/loss mới, không dùng PCA/deep learning và không extensive tuning DML/CF.'''

AUDIT_HISTORY = r'''\subsection*{Dấu vết kiểm toán từ Phase 1 đến Phase 2}
Phase 1 xác nhận panel 630 dòng không trùng khóa, giữ 87 biến kinh tế nguồn; sau transformations có 105 candidates, trong đó 12 design controls. Kiểm tra accounting identities, constant/near-constant variables, missingness, high-correlation pairs và risks từ tử số/mẫu số được lưu. Hai biến income/poverty bị loại bởi training-fold missingness rule 60\%, đưa Full final refit về 103. Correlation cao được ghi nhận, không dùng để loại hàng loạt vì Elastic Net có vai trò xử lý predictors tương quan.

Phase 2 mở rộng audit theo tỉnh/năm, nối flags vào đúng treatment/outcome years, xuất bảng chi tiết tám discrepancies, 120 preliminary outcomes và provenance. Universe mới có 106 candidates được review, quarantine 10, còn 96 trước missingness eligibility; Full final refit có 94. Tỷ trọng đất nông nghiệp được kiểm tra từ hai chỉ tiêu cùng đơn vị; đây là candidate mới có căn cứ dữ liệu, không là một confounder đã được xác nhận.

Không chỉnh sửa tám giá trị bất nhất chỉ để làm hai công thức growth khớp nhau. Official outcome được giữ, các trường hợp thiếu bằng chứng revision được ghi nguyên nhân chưa xác minh; sensitivity loại các dòng này được báo riêng. Cùng nguyên tắc, flags source/series breaks được sử dụng như thông tin kiểm toán, không được nâng thành nguyên nhân kinh tế đã chứng minh.'''

ALIGNMENT_HISTORY = r'''\subsection*{Mẫu phân tích và kiểm tra lịch ở cả hai giai đoạn}
Phase 1 đã thiết lập phép join đúng khóa tỉnh và năm thay vì lấy dòng kế tiếp. Panel 2015--2024 chỉ cho treatment years 2016--2023 khi đồng thời cần $t-1$ và $t+1$, nên từ 630 còn 504 observations, mỗi tỉnh tám treatment years. Không sinh outcome tương lai cho 2025. Unit tests có fixture thiếu năm và hai tỉnh để phát hiện ghép sai lịch hoặc qua tỉnh.

Phase 2 giữ nguyên 504 observations primary để đối chiếu, bổ sung kiểm tra trực tiếp treatment, outcome, lagged population và treatment history với copied raw panel. Việc dùng $t-1$ ngăn leakage số học từ $t+1$, nhưng không chứng minh số liệu đã có sẵn tại thời điểm ra quyết định nếu chúng được revision hồi tố.'''

METHOD_HISTORY = r'''\subsection*{Những nội dung tái sử dụng và điều chỉnh}
Hai giai đoạn dùng Tang--Zhou cho regularized nuisance learning và Ahrens et al. cho PLR-DML/cross-fitting; Stetter và Rehill hỗ trợ contextual predictors, heterogeneity interpretation và diagnostics. Không tái tạo số liệu của các paper. Tang--Zhou nghiên cứu chính sách nhị phân, còn đây là continuous share, nên treatment nuisance là regression và estimand là partial slope, không phải binary ATE.

Union hai selections là quyết định engineering để bàn giao. Grouped province folds, lag một năm, fixed RF/GRF settings, protected core và tolerance là adaptations được ghi rõ. Do không có R trong môi trường thực thi, code hiện có sử dụng scikit-learn và EconML; Phase 2 tiếp tục implementation đó, không đổi framework để cải thiện kết quả. Full-text supplied papers và reading notes được giữ tại thư mục references.'''

SELECTION_HISTORY = r'''\subsection*{Kết quả lựa chọn Phase 1 và thay đổi ở Phase 2}
Phase 1 cho Full/Lasso/EN final refit là 103/35/43 inputs; outcome-only và treatment-only coefficients được lưu riêng. Năm potential moderators và design controls được đưa vào downstream union theo design. Lasso--EN final Jaccard là 0,8140. Union stability cũ của Lasso 0,5967 và EN 0,5777 tính trên downstream sets có forced insertion, vì vậy không được diễn giải như stability thuần của penalization.

Phase 2 sửa cách báo cáo này bằng frequencies/Jaccard riêng cho outcome, treatment, coefficient-union trước forced insertion và một cột unforced loại cả protected variables khỏi coefficient sets. Pure union Jaccard hiện tại là 0,4211 cho Lasso và 0,4460 cho EN; các giá trị không trực tiếp so với metric downstream-union cũ. Selection chỉ tương đối ổn định và có thay thế đại diện trong nhóm correlated predictors.

Final refit nhỏ hơn mean outer p không là lỗi: final fit có training sample khác, alpha được CV lại và protected coverage được giữ. Không đánh giá frozen 33-feature list trên chính labels đã chọn nó rồi gọi là kiểm định độc lập.'''

PHASE1_FINDINGS = r'''Phase 1 cho Full R-loss nhỏ nhất ở cả DML và CF. Lasso dự báo $Y$ tốt hơn Full, EN dự báo $D$ tốt hơn Full, nhưng nuisance improvement không bảo đảm R-loss hay causal quality tốt hơn. Ba DML CI tại seed 1 đều chứa 0; CF calibration slopes đều âm. EN 43 được chuyển giao như một exploratory input set với 14 economic variables chưa có diễn giải đủ cơ sở, không phải adjustment set đã xác minh.

Các điểm này là lý do thực hiện Phase 2: review causal roles, bảo vệ economic core ngoài predictive selection, làm rõ pure stability, paired uncertainty và temporal robustness. Không dùng v2 để che hoặc thay thế bất lợi đã quan sát ở v1.'''

COMMON_REFERENCE_FINDINGS = r'''\subsection*{Cách đọc đối chiếu hai giai đoạn}
Hai bảng raw loss của Phase 1 và Phase 2 dùng reference nuisances riêng, nên chênh lệch raw loss giữa hai bảng không là bằng chứng improvement. Bảng common-reference tính lại OOF slopes của cả hai phases trên đúng Phase 2 residuals và cùng observations/seeds. Trong bảng đó, tất cả sáu Phase 2 losses đều cao hơn các giá trị Phase 1 tương ứng, với mức chênh lệch nhỏ; vì vậy không kết luận Phase 2 nâng predictive downstream performance.

Giá trị bổ sung của Phase 2 nằm ở specification review, bảo vệ economic core theo giả định, bộ biến gọn hơn và validation minh bạch. Khi adjustment universe thay đổi, projection slope cũng có thể đổi; không dùng một loss thấp để chứng nhận một causal specification, hay một loss cao để bác bỏ confounder có căn cứ.'''

ECONOMIC_HISTORY = r'''\subsection*{Diễn giải đầy đủ bộ biến bàn giao cuối}
Danh mục rà soát Phase 2 còn 48 UNEXPLAINED trên toàn bộ 106 candidates (bao gồm quarantine và biến không được chọn), không phải 48 biến trong Lasso. Sáu trong 14 biến cũ tiếp tục UNEXPLAINED; tám biến được chuyển sang PLAUSIBLE sau khi kiểm tra định nghĩa và viết cơ chế có giới hạn. Lasso final refit có 21 economic inputs, tất cả PLAUSIBLE; không có SUPPORTED causal mechanism được chứng nhận chỉ từ dữ liệu này.

Bảng tiếp theo ghép định nghĩa, transformation/unit, cơ chế và statistical evidence cho từng economic input được bàn giao. $f_Y,f_D,f_{Y\cup D}$ là tần suất coefficient khác 0 qua sáu outer fits của Lasso, \emph{trước} forced insertion. Vì vậy population hoặc trained labor có frequency bằng 0 vẫn được giữ theo protected-core assumption; điều này không phải kết quả Lasso tự lựa chọn chúng. All variables dùng $t-1$; ratios và unit conversions đầy đủ nằm trong transformation ledger. Design controls chỉ mã hóa vùng/năm, mang NOT\_APPLICABLE về economic mechanism.

Codebook hỗ trợ ý nghĩa và đơn vị, các nguồn Việt Nam/World Bank hỗ trợ broad development context; không có nguồn nào trong báo cáo chứng minh từng causal edge của bộ này. Các cơ chế có liên hệ allocation yếu (ví dụ literacy, students/teacher) vẫn cần review, không được trình bày như mandatory confounders đã được duyệt.'''

DAG_HISTORY = r'''\subsection*{Những thay đổi DAG qua hai giai đoạn}
Phase 1 cung cấp initial/final high-level proposed DAG theo nhóm kinh tế và mapping, cùng cảnh báo unobserved confounding, mediators/colliders và temporal order. Phase 2 giữ phần causal structure đó, bổ sung detailed graph cho mười protected variables, edge-level mechanism/evidence/remaining assumptions và variable-to-node mapping cho toàn bộ candidates, kể cả các biến không nối cạnh.

Nét đứt ở detailed DAG chỉ các causal hypotheses chưa xác minh. Feature inclusion/exclusion là annotation độc lập với causal structure. Vì thế không xóa cạnh khi Lasso cho coefficient 0 và không thêm cạnh khi một proxy được chọn. Acyclic checks đã chạy ở cả hai giai đoạn; chúng kiểm tra tính hợp lệ hình thức, không chứng minh backdoor completeness.'''

HANDOVER = r'''\subsection*{Bàn giao tổng hợp và kiểm chứng tái lập}
Hai giai đoạn đã thực thi tổng cộng 48 model configurations: sáu primary Phase 1 và 42 Phase 2 (sáu primary cùng sáu sensitivity scenarios), mỗi configuration có hai seeds. Đây là 96 seed-level configurations, không phải 96 datasets độc lập. Báo cáo final đọc lại artifacts, không chạy thêm mô hình hoặc chọn lại specification.

Các kiểm tra độc lập gồm chín tests Phase 1 và 11 tests Phase 2: exact calendar joins, separation tỉnh, cluster-score algebra đối chiếu statsmodels, train-only scaling/imputation, shared reference residuals, pure selection, weighted calibration equivalence, sample definitions và DAG cycles. Source/config/dependency locks, execution logs, OOF predictions và hashes được giữ để kiểm tra. Không tuyên bố refit lại toàn bộ experiments chỉ vì xây báo cáo tổng hợp.

\begin{itemize}
\item Báo cáo chính: \path{reports/feature_engineering_report_final.pdf} và editable \path{reports/feature_engineering_report_final.tex}.
\item Dữ liệu khuyến nghị, Full/Lasso/EN trước imputation và exploratory refit: \path{feature_engineering/outputs/regularization_feature_engineering_phase2/}. Đánh giá lại dùng before-imputation và preprocessing train-only; bản refit dùng median toàn mẫu chỉ cho thăm dò.
\item Phase 1 artifacts: \path{feature_engineering/outputs/regularization_feature_engineering/}. Báo cáo v1 tham chiếu: \path{reports/archive/feature_engineering_report_v1.pdf}; v2 PDF/TeX giữ cùng Phase 2 artifacts.
\item Source baseline: \path{feature_engineering/src/}; source Phase 2: \path{feature_engineering/phase2/}; source report/packaging final: \path{feature_engineering/final/}.
\item Cấu hình chạy lại, dictionaries/ledger, selection manifests, interpretation, DAGs và logs được chỉ dẫn tại \path{feature_engineering/README.md} và \path{feature_engineering/phase2/README.md}.
\end{itemize}

Repository cleanup chỉ bỏ cache, text extraction tạm, LaTeX scratch và ZIP/PDF trùng; papers được gom vào references, v1 vào archive. Môi trường Python cài sẵn được chuyển ra ngoài repo và giữ compatibility symlink. Dữ liệu gốc và toàn bộ Phase 1 artifacts giữ nguyên hashes. Ledger \path{reports/repository_cleanup.json} liệt kê từng thao tác; final manifest/validation receipt ghi nguồn và kiểm tra report.

\noindent\textbf{Lưu ý về trạng thái final.} Engineering handoff đã hoàn tất trong phạm vi thực nghiệm đã mô tả. Adoption chính thức, causal identification, verified vintage/revision và Priority 2 vẫn giữ trạng thái riêng trong bảng WP; không đổi thành COMPLETED chỉ vì đã đóng gói báo cáo.'''


if __name__ == '__main__':
    main()
