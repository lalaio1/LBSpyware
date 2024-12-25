# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['C:\\Users\\lalaio1\\Desktop\\LBSpyware\\scripts\\LBSpyware.pyw'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=['Cryptodome'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=2,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [('O', None, 'OPTION'), ('O', None, 'OPTION')],
    name='LBS',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity='lalaio1',
    entitlements_file=None,
    version='C:\\Users\\lalaio1\\Desktop\\LBSpyware\\versionfile\\version.txt',
    icon=['assets\\alban.ico'],
)
