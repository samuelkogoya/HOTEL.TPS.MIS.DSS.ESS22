import re

with open('generate.py', 'r', encoding='utf-8') as f:
    content = f.read()

start_idx = content.find("html = f'''<!DOCTYPE html>")
end_idx = content.find("    <script>", start_idx)

if start_idx != -1 and end_idx != -1:
    with open('new_html.txt', 'r', encoding='utf-8') as f2:
        new_html = f2.read()
    
    new_content = content[:start_idx] + new_html + content[end_idx:]
    with open('generate.py', 'w', encoding='utf-8') as f:
        f.write(new_content)
        print("Patched successfully")
else:
    print("Could not find boundaries")
