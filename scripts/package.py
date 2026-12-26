"""Create reproducible downloads from the examples in assets/."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

base = Path(__file__).resolve().parents[1] / 'assets'
for folder in ('harbor/crash-peak', 'examples/tubes', 'examples/racing', 'examples/chn-t1', 'examples/wingbench',
               'examples/bar', 'examples/drag-screen'):
    src = base / folder
    with ZipFile(src.with_suffix('.zip'), 'w') as z:
        for f in sorted(src.rglob('*')):
            if not f.is_file() or any(x.startswith('.') or x == '__pycache__' for x in f.relative_to(src).parts):
                continue
            info = ZipInfo(f.relative_to(src.parent).as_posix())
            info.external_attr = (0o100755 if f.suffix == '.sh' else 0o100644) << 16
            z.writestr(info, f.read_bytes(), compress_type=ZIP_DEFLATED)
