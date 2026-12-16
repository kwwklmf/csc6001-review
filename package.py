"""Build a deterministic offline ZIP. Keep the archive itself outside its payload."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import os
os.chdir(Path(__file__).resolve().parent)
root=Path("docs")
def archive(dest,files,base):
    with ZipFile(dest,"w") as z:
        for f in sorted(files):
            info=ZipInfo(f.relative_to(base).as_posix())
            info.external_attr=0o100644 << 16
            z.writestr(info,f.read_bytes(),compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(dest) as z:
        assert z.testzip() is None
        print(dest,len(z.namelist()),dest.stat().st_size)
files=[f for f in root.rglob('*') if f.suffix in ('.js','.css','.png','.svg','.html')]
assert (root/'index.html') in files
archive(root/'csc6001-offline.zip',files,root)
source=[f for directory in ('assets','content') for f in Path(directory).rglob('*') if f.suffix in ('.md','.js','.css','.png','.svg','.json')]
source.extend(Path(n) for n in ('build.py','verify.cjs','package.py','coverage.md','coverage.json','README.md'))
archive(Path('csc6001-source.zip'),source,Path('.'))

