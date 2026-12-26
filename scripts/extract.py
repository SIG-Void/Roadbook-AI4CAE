"""Extract two interface impulses from the Bang & Shin archive, without a solver."""
import csv
import hashlib
import io
import sys
from pathlib import Path
from zipfile import ZipFile

archive = Path(sys.argv[1])
assert hashlib.sha256(archive.read_bytes()).hexdigest() == '5ff6ecaa9fde68bd8d97e1aac9337638c9971de505592216bffb3604ab345dd3'
output = Path(__file__).resolve().parents[1] / 'assets/harbor/crash-peak/environment/input'
with ZipFile(archive) as source:
    for wall in ['2p0', '2p5']:
        case = f'cb_t{wall}_v060'
        with source.open(f'fe_inputs/{case}/{case}T01.csv') as raw:
            rows = csv.reader(io.TextIOWrapper(raw, encoding='latin-1'))
            header = next(rows)
            assert 'tube_to_impactor FNZ' in ' '.join(header[64].split())
            with (output / f'{case}.csv').open('w', newline='') as f:
                writer = csv.writer(f, lineterminator='\n')
                writer.writerow(['time_s', 'impulse_z_Ns'])
                for row in rows:
                    if float(row[0]) > 0.006:
                        break
                    writer.writerow([row[0], row[64]])
