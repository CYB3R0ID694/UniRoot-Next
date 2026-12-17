import os, zipfile
root = r'C:\Users\Mahan\Documents\UniROOT'
tmp = r'C:\Users\Mahan\AppData\Local\Temp\opencode'
out = os.path.join(root, 'UniROOT-S23-Handoff.zip')
items = []
def add(path, arc=None):
    items.append((path, arc or os.path.relpath(path, root).replace('\\', '/')))
add(os.path.join(root, 'AGENTS.md'))
add(os.path.join(root, 'S23-HANDOFF', 'PROMPT.md'))
add(os.path.join(root, 'UniRoot-Next-S23-fixedlkm.apk'), 'UniRoot-Next-S23-fixedlkm.apk')
for f in ['app/build.gradle.kts','app/proguard-rules.pro','app/src/main/AndroidManifest.xml',
          'build.gradle.kts','settings.gradle.kts','gradle.properties','local.properties',
          'gradlew','gradlew.bat','gradle/wrapper/gradle-wrapper.properties','gradle/wrapper/gradle-wrapper.jar']:
    p = os.path.join(root, f)
    if os.path.exists(p): add(p)
for base, dirs, files in os.walk(os.path.join(root, 'app', 'src')):
    for f in files:
        p = os.path.join(base, f)
        add(p)
u = os.path.join(tmp, 'upstream47')
for f in ['exp.c','elf_parser.c','aes256.h','include.inc','libcxx.S','jni.c','dfjni.h',
          'splicehelper','build.sh','dfroot.c','dfroot_fixed.c']:
    p = os.path.join(u, f)
    if os.path.exists(p): add(p, 'upstream47/' + f)
for f in os.listdir(os.path.join(u, 'ko')):
    add(os.path.join(u, 'ko', f), 'upstream47/ko/' + f)
add(os.path.join(u, 'lkm', 'dfroot.c'), 'upstream47/lkm/dfroot.c')
add(os.path.join(u, 'lkm', 'rebuild.sh'), 'upstream47/lkm/rebuild.sh')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_STORED, allowZip64=True) as z:
    for p, a in items:
        z.write(p, a)
print('zip', out, 'files', len(items), 'bytes', os.path.getsize(out))
