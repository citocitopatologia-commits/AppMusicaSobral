"""Acrescenta ao AndroidManifest.xml gerado pelo Capacitor as permissões de áudio/microfone."""
import sys

path = "android/app/src/main/AndroidManifest.xml"
xml = open(path, encoding="utf-8").read()

extra = """
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <uses-permission android:name="android.permission.WAKE_LOCK" />
    <uses-feature android:name="android.hardware.microphone" android:required="false" />
"""

if "android.permission.RECORD_AUDIO" in xml:
    print("Permissões já presentes, nada a fazer.")
    sys.exit(0)

xml = xml.replace("</manifest>", extra + "</manifest>")
open(path, "w", encoding="utf-8").write(xml)
print("AndroidManifest.xml atualizado.")
