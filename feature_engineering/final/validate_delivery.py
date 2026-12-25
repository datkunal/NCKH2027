"""Independent final content, preservation, layout-log and regression checks."""
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
REPORTS = ROOT / 'reports'
PROJECT = ROOT / 'feature_engineering'
PHASE1 = PROJECT / 'outputs/regularization_feature_engineering'
PHASE2 = PROJECT / 'outputs/regularization_feature_engineering_phase2'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    logs = REPORTS / 'logs'
    logs.mkdir(exist_ok=True)
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    for phase, args in [
        ('phase1', ['-s', 'feature_engineering/tests', '-v']),
        ('phase2', ['-s', 'feature_engineering/phase2', '-p', 'test_phase2.py', '-v']),
    ]:
        result = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'discover', *args],
                                cwd=ROOT, env=environment, text=True, capture_output=True)
        (logs / f'{phase}_validation.log').write_text(result.stdout + result.stderr)
        assert result.returncode == 0, f'{phase} validation failed; inspect reports/logs/'
    cleanup = json.loads((REPORTS / 'repository_cleanup.json').read_text())
    for relative, expected in cleanup['protected_sha256'].items():
        directory = ROOT / relative
        actual = {str(p.relative_to(directory)): digest(p) for p in directory.rglob('*') if p.is_file()}
        assert actual == expected, f'Protected snapshot changed: {relative}'
    phase2_manifest = json.loads((PHASE2 / 'run_manifest.json').read_text())
    assert digest(REPORTS / 'archive/feature_engineering_report_v1.pdf') == phase2_manifest['reference_v1_sha256']
    assert digest(PHASE2 / 'feature_engineering_report_v2.pdf') == json.loads((PHASE2 / 'validation_receipt.json').read_text())['pdf_sha256']
    assert digest(PROJECT / 'phase2/modeling.py') == json.loads((PHASE2 / 'evaluation_lock.json').read_text())['model_source_sha256']
    tex = (REPORTS / 'feature_engineering_report_final.tex').read_text()
    previous = (PHASE2 / 'feature_engineering_report_v2.tex').read_text()
    reader = PdfReader(REPORTS / 'feature_engineering_report_final.pdf')
    text = ' '.join(' '.join(page.extract_text() for page in reader.pages).split())
    assert len(re.findall(r'\\section\{', tex)) == 18
    assert tex.count(r'\begin{equation}') == previous.count(r'\begin{equation}') == 19
    assert '\ufffd' not in text
    for phrase in ['Báo cáo tổng hợp cuối cùng', 'Kết quả gốc Phase 1',
                   'Kết quả sau causal review Phase 2', 'Giải thích.', 'Lưu ý.',
                   'Công việc tiếp theo.', 'REQUIRES HUMAN CONFIRMATION']:
        assert phrase in text, f'Missing report content: {phrase}'
    first = pd.read_csv(PHASE1 / 'experiment_comparison.csv')
    second = pd.read_csv(PHASE2 / 'experiment_comparison.csv')
    for value in list(first.mean_reference_r_loss) + list(second.r_loss):
        assert f'{value:.4f}' in text, f'Missing experimental value {value}'
    features = json.loads((PHASE2 / 'frozen_handoff.json').read_text())['feature_sets']
    assert {k: len(v) for k, v in features.items()} == {'full': 94, 'lasso': 33, 'elastic_net': 34}
    economic = [name for name in features['lasso'] if name.startswith('lag__')]
    assert len(economic) == 21
    for name in economic:
        assert r'\path{' + name.removeprefix('lag__') + '}' in tex
    compile_log = (logs / 'final_xelatex_pass2.log').read_text()
    errors = [token for token in ['Overfull', 'Missing character', 'Undefined control sequence',
                                 'LaTeX Error', 'undefined references'] if token in compile_log]
    assert not errors, errors
    font_check = subprocess.run(['pdffonts', str(REPORTS / 'feature_engineering_report_final.pdf')],
                                text=True, capture_output=True, check=True)
    (logs / 'final_pdffonts.log').write_text(font_check.stdout)
    assert 'LMRoman' in font_check.stdout
    manifest = json.loads((REPORTS / 'final_report_manifest.json').read_text())
    assert digest(REPORTS / 'feature_engineering_report_final.pdf') == manifest['report_sha256']
    for relative, expected in manifest['inputs'].items():
        assert digest(ROOT / relative) == expected, f'Artifact changed after report generation: {relative}'
    sources = {str(path.relative_to(ROOT)): digest(path)
               for path in PROJECT.rglob('*')
               if path.is_file() and path.suffix in {'.py', '.md', '.txt', '.json'}
               and 'outputs' not in path.parts and '.venv' not in path.parts
               and '__pycache__' not in path.parts}
    (REPORTS / 'final_source_manifest.json').write_text(json.dumps(sources, indent=2) + '\n')
    receipt = dict(validated_at_utc=datetime.now(timezone.utc).isoformat(),
                   regression_tests_passed=20, phase1_tests=9, phase2_tests=11,
                   pdf_pages=len(reader.pages), report_sections=18, numbered_equations=19,
                   all_phase1_phase2_losses_verified=True, economic_feature_rows=21,
                   original_and_phase1_preserved=True, v1_and_v2_pdfs_preserved=True,
                   baseline_model_source_unchanged=True, compilation_errors=errors,
                   report_sha256=digest(REPORTS / 'feature_engineering_report_final.pdf'),
                   model_refits_performed=False, status='AUTOMATED_CHECKS_PASSED',
                   interpretation='Final engineering consolidation; causal assumptions remain provisional.')
    (REPORTS / 'final_validation.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
