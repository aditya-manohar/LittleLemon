from pathlib import Path

p = Path("littlelemon/settings.py")
s = p.read_text(encoding="utf-8")

s = s.replace(
    "'django.contrib.staticfiles',",
    "'django.contrib.staticfiles',\n    'rest_framework',\n    'restaurant',"
)

p.write_text(s, encoding="utf-8")
