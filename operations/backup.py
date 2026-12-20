"""Create a consistent local snapshot outside the repository."""
import os,sqlite3,sys
from pathlib import Path
os.umask(0o077)
source=Path(os.environ['FIXCORE_DB']).resolve(strict=True)
target=Path(sys.argv[1]).resolve()
if Path(__file__).resolve().parents[1] in target.parents:
    raise SystemExit('Choose a backup destination outside the project.')
target.touch(exist_ok=False)
with sqlite3.connect(source.as_uri()+'?mode=ro',uri=True) as db,sqlite3.connect(target) as copy:
    db.backup(copy)
    if copy.execute('pragma integrity_check').fetchone()!=('ok',):
        raise SystemExit('Backup failed integrity check')
print('Backup verified')
