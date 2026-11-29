# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all
import os
import sys

datas = [('freeAIModels', 'freeAIModels')]
binaries = []
hiddenimports = ['primp', 'curl_cffi', 'aiohttp', 'urllib.robotparser', 'html.parser', 'core', 'core.registry', 'core.backends', 'core.keys', 'core.rotation', 'core.sanitize', 'core.watermark', 'core.setup', 'core.buildinfo', 'core.server']
# Use hooks for litprinter
tmp_ret = collect_all('litprinter')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('tiktoken')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('tiktoken')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]

a = Analysis(
    ['/opt/unified-gateway/core/server.py'],
    pathex=['/opt/unified-gateway'],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=['/opt/unified-gateway/hooks/rthook-fix-path.py'],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='unifiedgateway',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
