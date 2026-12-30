from pathlib import Path
import re

p = Path("littlelemon/settings.py")
s = p.read_text(encoding="utf-8")

if "import os" not in s:
    s = "import os\n" + s

database_config = """DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'littlelemon',
        'USER': 'root',
        'PASSWORD': os.environ.get('MYSQL_PASSWORD', ''),
        'HOST': '127.0.0.1',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
        },
    }
}"""

s, count = re.subn(
    r"(?ms)^DATABASES\s*=\s*\{.*?^\}",
    database_config,
    s,
    count=1
)

if count == 0:
    raise SystemExit("Could not find the existing DATABASES setting. No changes made.")

p.write_text(s, encoding="utf-8")
print("Django DATABASES configuration updated.")
