from pathlib import Path

p = Path("littlelemon/settings.py")
s = p.read_text(encoding="utf-8")

s = s.replace(
    "    'rest_framework',",
    "    'rest_framework',\n    'rest_framework.authtoken',\n    'djoser',"
)

s = s.replace("'DIRS': [],", "'DIRS': [BASE_DIR / 'templates'],")

s += """

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
}

"""
p.write_text(s, encoding="utf-8")
