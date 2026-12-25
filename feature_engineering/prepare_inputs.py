"""Copy the minimum original inputs without overwriting an existing changed snapshot."""
from pathlib import Path
import shutil
import hashlib
import json
ROOT=Path(__file__).resolve().parent
ORIGINAL=ROOT.parent/'original_data_process'
PATHS=['data/processed/panel_clean.csv','data/processed/observations_clean.csv','data/processed/corrections.csv','data/interim/base/indicators.csv','data/interim/base/provinces.csv']
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    dest=ROOT/'data/input';dest.mkdir(parents=True,exist_ok=True)
    manifest=[]
    for name in PATHS:
        source=ORIGINAL/name;target=dest/source.name
        if target.exists() and digest(target)!=digest(source):
            raise RuntimeError(f'Input snapshot differs; preserve it and choose a new working directory: {target}')
        if not target.exists():shutil.copy2(source,target)
        manifest.append(dict(source=str(source.relative_to(ROOT.parent)),copy=str(target.relative_to(ROOT)),sha256=digest(target)))
    (dest/'snapshot_manifest.json').write_text(json.dumps(manifest,indent=2))
    print(f'Verified {len(manifest)} input copies. Original files unchanged.')
if __name__=='__main__':main()
