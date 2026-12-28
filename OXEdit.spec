# PyInstaller settings for dist\OXEdit.exe (one file, no console). Run build_exe.bat to use it.
import re

# Large parts that PyInstaller collects but the editor does not use: the software OpenGL
# renderer, QML/Quick, PDF, the virtual keyboard, Qt's own translations and Pillow's AVIF codec.
UNUSED = re.compile(r"opengl32sw|Qt6(Quick|Qml|Pdf|VirtualKeyboard|OpenGL|Network)|QtNetwork"
                    r"|qtvirtualkeyboard|qpdf|networkinformation|[\\/]tls[\\/]|[\\/]translations[\\/]|_avif",
                    re.IGNORECASE)


def used(files):
    return [f for f in files if not UNUSED.search(f[0])]


a = Analysis(
    ["src/oxedit/__main__.py"],
    pathex=["src"],
    datas=[("src/oxedit/resources", "oxedit/resources")],
    excludes=["tkinter", "unittest", "numpy", "oxedit.tests"],
)
exe = EXE(
    PYZ(a.pure),
    a.scripts,
    used(a.binaries),
    used(a.datas),
    name="OXEdit",
    icon="src/oxedit/resources/oxedit.ico",
    console=False,
    upx=False,
)
