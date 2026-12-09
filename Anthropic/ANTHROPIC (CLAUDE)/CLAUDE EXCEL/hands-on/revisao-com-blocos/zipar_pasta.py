import sys, zipfile, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
assert not out.exists()
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(src.rglob('*')):
        if f.is_file():
            z.write(f, f.relative_to(src).as_posix())
print('ok', out)
