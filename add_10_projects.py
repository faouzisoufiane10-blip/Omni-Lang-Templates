import os

base = r"C:\Users\user\Desktop\omni-lang-templates\templates"

projects = [
    ("go", "microservice-starter", "main.go", 'package main\n\nimport "fmt"\n\nfunc main() {\n\tfmt.Println("Hello Go Microservice")\n}'),
    ("ruby", "cli-scraper-starter", "main.rb", 'puts "Hello Ruby Scraper"'),
    ("php", "blog-api-starter", "index.php", '<?php\necho "Hello PHP Blog API";\n?>'),
    ("cpp", "algorithm-starter", "main.cpp", '#include <iostream>\n\nint main() {\n\tstd::cout << "Hello C++ Algorithms\\n";\n\treturn 0;\n}'),
    ("java", "console-oop-starter", "Main.java", 'public class Main {\n\tpublic static void main(String[] args) {\n\t\tSystem.out.println("Hello Java OOP");\n\t}\n}'),
    ("typescript", "node-api-starter", "index.ts", 'console.log("Hello TypeScript API");'),
    ("swift", "cli-starter", "main.swift", 'print("Hello Swift CLI")'),
    ("kotlin", "cli-starter", "Main.kt", 'fun main() {\n\tprintln("Hello Kotlin CLI")\n}'),
    ("dart", "cli-starter", "main.dart", 'void main() {\n\tprint("Hello Dart CLI");\n}'),
    ("csharp", "console-starter", "Program.cs", 'using System;\n\nclass Program {\n\tstatic void Main() {\n\t\tConsole.WriteLine("Hello C# Console");\n\t}\n}')
]

for lang, proj, filename, code in projects:
    proj_dir = os.path.join(base, lang, proj)
    src_dir = os.path.join(proj_dir, "src")
    os.makedirs(src_dir, exist_ok=True)
    
    # Write Code
    with open(os.path.join(src_dir, filename), "w", encoding="utf-8") as f:
        f.write(code)
        
    # Write README
    readme = f"# {lang.capitalize()} {proj.replace('-', ' ').title()}\n\nStarter template for {lang}."
    with open(os.path.join(proj_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme)
        
    # Write BOOK (in Arabic as requested)
    book = f"""# BOOK: {lang.capitalize()} {proj.replace('-', ' ').title()}

## 1. كيفاش تقاد هاد المشروع؟
هاد المشروع تصاوب بلغة البرمجة **{lang.capitalize()}**. 
الهدف ديالو هو يعطيك الأساس (الهيكل) واجد باش تبدا تبرمج ديريكت بلا ما تضيع الوقت في إعداد الملفات الأولية. 
الكود كيبدا من ملف `{filename}` اللي كاين فمجلد `src`.

## 2. فاش غينفعنا هاد المشروع؟
هاد القالب (Template) عندو بزاف ديال الفوائد:
- **للمبتدئين:** كيعطيك مثال حي كيفاش كيتكتب الكود الأساسي ديال {lang.capitalize()}.
- **للمحترفين:** كيوفر عليك 10 دقايق ديال صناعة الملفات وتجهيز البيئة كل مرة تبغي تبدا مشروع جديد.
- **للتطوير:** تقدر تزيد عليه الكود ديالك وتحولو لبرنامج كبير، موقع، أو أداة حقيقية.

## 3. شرح الكود الموجود
الكود الحالي بسيط جداً، وفيه أمر واحد كيطبع جملة ترحيبية. هادي هي النقطة الأولى اللي كيبدا منها أي مبرمج باش يتأكد أن اللغة خدامة عندو في الحاسوب بنجاح.
"""
    with open(os.path.join(proj_dir, "BOOK.md"), "w", encoding="utf-8") as f:
        f.write(book)

print("Created 10 projects!")
