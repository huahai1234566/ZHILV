import os

templates_dir = 'templates'
files = [
    'ai.html', 'ar.html'
]

for filename in files:
    filepath = os.path.join(templates_dir, filename)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        content = content.replace('rgba(102, 126, 234,', 'rgba(92, 184, 92,')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated: {filename}")
    else:
        print(f"File not found: {filename}")

print("\nAll files updated successfully!")
