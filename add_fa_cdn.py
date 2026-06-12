import os, glob

template_dir = r'D:\桌面\HTML CSS\zhilvfeiyi\templates'
fa_cdn = '<link rel="stylesheet" href="https://cdn.bootcdn.net/ajax/libs/font-awesome/6.4.0/css/all.min.css">'

for filepath in glob.glob(os.path.join(template_dir, '*.html')):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    if 'font-awesome' in content:
        continue

    # Insert FA CDN after the style.css link, or after <title> if no style.css
    if '/static/css/style.css' in content:
        content = content.replace(
            '<link rel="stylesheet" href="/static/css/style.css">',
            '<link rel="stylesheet" href="/static/css/style.css">\n    ' + fa_cdn
        )
    elif '<title>' in content:
        # Insert after <title> line
        import re
        content = re.sub(r'(<title>.*?</title>)', r'\1\n    ' + fa_cdn, content, count=1)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Added FA CDN to: {os.path.basename(filepath)}')

print('Done')
