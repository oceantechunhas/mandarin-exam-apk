import os, shutil

manifest_path = os.path.join("android", "app", "src", "main", "AndroidManifest.xml")
with open(manifest_path, "r", encoding="utf-8") as f:
    xml = f.read()

perms = [
    '<uses-permission android:name="android.permission.RECORD_AUDIO" />',
    '<uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />',
]
for p in perms:
    if p not in xml:
        xml = xml.replace("<application", f"    {p}\n\n    <application", 1)

if "<queries>" not in xml:
    queries_block = """    <queries>
        <intent>
            <action android:name="android.intent.action.TTS_SERVICE" />
        </intent>
        <intent>
            <action android:name="android.speech.RecognitionService" />
        </intent>
    </queries>"""
    xml = xml.replace("</manifest>", f"{queries_block}\n</manifest>", 1)

with open(manifest_path, "w", encoding="utf-8") as f:
    f.write(xml)

# Copy custom app icon to Android mipmap folders
icon_src = os.path.join("www", "icon-512.png")
res_dir = os.path.join("android", "app", "src", "main", "res")
if os.path.exists(icon_src) and os.path.exists(res_dir):
    for d in os.listdir(res_dir):
        if d.startswith("mipmap-"):
            full_d = os.path.join(res_dir, d)
            if os.path.isdir(full_d):
                for fname in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
                    target = os.path.join(full_d, fname)
                    if os.path.exists(target):
                        shutil.copyfile(icon_src, target)

print("AndroidManifest.xml & launcher icons patched successfully!")
