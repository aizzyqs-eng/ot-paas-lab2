import os

from flask import Flask, render_template_string

app = Flask(__name__)

VERSION = "1.1"
MESSAGE = "После обновления приложение показывает версию 1.1."
PAGE = """<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hello, PaaS! — Лабораторная работа № 2</title>
  <style>
    body { margin: 0; color: #202c33; font: 18px/1.5 system-ui, sans-serif; }
    main { max-width: 640px; margin: 48px auto; padding: 0 24px; }
    header { color: #315568; font-size: 15px; }
    h1 { margin: 12px 0; font-size: 38px; line-height: 1.15; }
    dl { display: grid; grid-template-columns: 90px 1fr; gap: 8px; }
    dt { color: #52646c; } dd { margin: 0; }
  </style>
</head>
<body>
  <main>
    <header>Облачные технологии · Лабораторная работа № 2</header>
    <h1>Hello, PaaS!</h1>
    <p>{{ message }}</p>
    <dl><dt>Студент</dt><dd>Харитонов А. Ю.</dd><dt>Версия</dt><dd>{{ version }}</dd></dl>
  </main>
</body>
</html>"""


@app.get("/")
def index():
    return render_template_string(PAGE, message=MESSAGE, version=VERSION)


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", "5052")))
