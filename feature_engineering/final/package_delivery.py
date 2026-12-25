"""Create one complete repository delivery outside the working repository."""
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[2]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    reports = ROOT / 'reports'
    destination = ROOT.parent / 'deliverables'
    destination.mkdir(exist_ok=True)
    validation = json.loads((reports / 'final_validation.json').read_text())
    assert validation['status'] == 'AUTOMATED_CHECKS_PASSED'
    assert digest(reports / 'feature_engineering_report_final.pdf') == validation['report_sha256']
    files = {ROOT / name for name in ['README.md', 'AGENTS.md', '.gitignore']}
    for directory in ['original_data_process', 'feature_engineering', 'reports']:
        files.update((ROOT / directory).rglob('*'))
    files = sorted(path for path in files if path.is_file()
                   and '.venv' not in path.parts
                   and ('original_data_process' in path.parts or '__pycache__' not in path.parts)
                   and path.suffix != '.zip'
                   and path not in {reports / 'delivery_inventory.json', reports / 'package_receipt.json'})
    inventory = {str(path.relative_to(ROOT)): digest(path) for path in files}
    inventory_path = destination / 'NCKH2027_delivery_inventory.json'
    inventory_path.write_text(json.dumps(inventory, indent=2) + '\n')
    archive = destination / 'NCKH2027_final_deliverables.zip'
    with ZipFile(archive, 'w', ZIP_DEFLATED, compresslevel=6) as bundle:
        for path in files:
            bundle.write(path, str(Path(ROOT.name) / path.relative_to(ROOT)))
        bundle.write(inventory_path, str(Path(ROOT.name) / 'reports/delivery_inventory.json'))
    with ZipFile(archive) as bundle:
        assert bundle.testzip() is None
        for relative, expected in inventory.items():
            assert hashlib.sha256(bundle.read(f'{ROOT.name}/{relative}')).hexdigest() == expected, relative
    receipt = dict(archive=str(archive), bytes=archive.stat().st_size, files=len(files) + 1,
                   sha256=digest(archive), crc_verified=True, all_inventory_hashes_verified=True,
                   original_snapshot_included=True, installed_environment_included=False,
                   includes='Final report/source, both historical experiment sets, code/configs/dependencies, copied inputs and complete original snapshot; excludes Git history and installed environment.')
    (destination / 'NCKH2027_package_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
