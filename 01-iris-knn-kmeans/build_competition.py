"""从唯一来源生成完整平台包：python build_competition.py。"""
from pathlib import Path
import hashlib
import json
import shutil
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent


def build():
    dist = ROOT / 'dist'
    dist.mkdir(exist_ok=True)
    destination = dist / 'competition-upload-v002.zip'
    with tempfile.TemporaryDirectory(prefix='qidian-topic01-') as directory:
        package = Path(directory) / 'package'
        shutil.copytree(ROOT / 'competition/package', package, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        for name in ['train.csv', 'validation.csv']:
            shutil.copy2(ROOT / 'lesson/data' / name, package / 'train' / name)
        (package / 'train/public').mkdir(exist_ok=True)
        for file in (ROOT / 'lesson/public').glob('*.html'):
            shutil.copy2(file, package / 'train/public' / file.name)
        with zipfile.ZipFile(destination, 'w', zipfile.ZIP_DEFLATED) as archive:
            for file in sorted(package.rglob('*')):
                if file.is_file():
                    archive.write(file, file.relative_to(package).as_posix())
    result = {'archive': str(destination), 'bytes': destination.stat().st_size,
              'sha256': hashlib.sha256(destination.read_bytes()).hexdigest()}
    print(json.dumps(result, ensure_ascii=False))
    return destination


if __name__ == '__main__':
    build()
