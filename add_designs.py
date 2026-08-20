import os

base = r"C:\Users\user\Desktop\omni-lang-templates\templates"

# 1. PHP Design
php_dir = os.path.join(base, "php", "blog-api-starter", "src")
php_code = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>مدونة PHP - قالب جاهز</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f7f6; color: #333; margin: 0; padding: 0; }
        header { background-color: #4a90e2; color: white; padding: 20px; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
        .container { max-width: 800px; margin: 40px auto; padding: 20px; background: white; border-radius: 8px; box-shadow: 0 4px 15px rgba(0,0,0,0.05); }
        .card { border-left: 5px solid #4a90e2; padding: 15px; margin-bottom: 20px; background: #fafafa; }
        h2 { color: #4a90e2; }
    </style>
</head>
<body>
    <header>
        <h1>قالب مدونة PHP جاهز 🚀</h1>
        <p>تم تصميم هذا القالب ليكون واجهة أمامية احترافية</p>
    </header>
    <div class="container">
        <div class="card">
            <h2>المقال الأول</h2>
            <p>هذا النص هو مثال لكيفية ظهور المقالات في موقعك. التصميم متجاوب وجاهز للاستخدام.</p>
        </div>
        <div class="card">
            <h2>المقال الثاني</h2>
            <p>يمكنك ربط هذه الواجهة بقاعدة بيانات لعرض المقالات ديناميكياً.</p>
        </div>
    </div>
</body>
</html>"""
if os.path.exists(php_dir):
    with open(os.path.join(php_dir, "index.php"), "w", encoding="utf-8") as f:
        f.write(php_code)

# 2. JS / Express Design
js_dir = os.path.join(base, "javascript", "express-api-starter", "src")
os.makedirs(os.path.join(js_dir, "public"), exist_ok=True)
html_code = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Express Landing Page</title>
    <style>
        body { font-family: Arial, sans-serif; background: #282c34; color: white; text-align: center; padding-top: 100px; margin:0;}
        .btn { background: #61dafb; color: #282c34; padding: 15px 30px; text-decoration: none; border-radius: 25px; font-weight: bold; font-size: 18px; transition: 0.3s; }
        .btn:hover { background: #fff; }
    </style>
</head>
<body>
    <h1>Welcome to Your Node.js App</h1>
    <p style="margin-bottom: 40px; color: #ccc;">A beautifully designed, ready-to-use fullstack template.</p>
    <a href="#" class="btn">Get Started</a>
</body>
</html>"""
with open(os.path.join(js_dir, "public", "index.html"), "w", encoding="utf-8") as f:
    f.write(html_code)

# update index.js to serve the HTML
js_index = """const express = require('express');
const app = express();
const path = require('path');

app.use(express.static(path.join(__dirname, 'public')));

app.listen(3000, () => {
  console.log('Server running on http://localhost:3000');
});
"""
with open(os.path.join(js_dir, "index.js"), "w", encoding="utf-8") as f:
    f.write(js_index)

print("Designs added successfully!")
