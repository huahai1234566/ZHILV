import os

templates_dir = 'templates'
files = [
    'index.html', 'login.html', 'workshop.html', 'settings.html',
    'project2.html', 'project.html', 'orders.html', 'master.html',
    'inheritor.html', 'favorites.html', 'experience.html', 
    'certificates.html', 'ar.html', 'ai.html'
]

for filename in files:
    filepath = os.path.join(templates_dir, filename)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        content = content.replace('#667eea', '#5CB85C')
        content = content.replace('#764ba2', '#43A047')
        content = content.replace('#f5576c', '#E53935')
        content = content.replace('#f5f5f5', '#f0f9f0')
        content = content.replace('#f8f8f8', '#f8fff8')
        content = content.replace('#eee', '#e0f2e0')
        content = content.replace('#ddd', '#c8e6c9')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated: {filename}")
    else:
        print(f"File not found: {filename}")

print("\nAll files updated successfully!")
