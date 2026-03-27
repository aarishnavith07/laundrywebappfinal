import os, re
template_dir = 'templates'
for root, dirs, files in os.walk('routes'):
    for file in files:
        if file.endswith('.py'):
            with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                content = f.read()
            matches = re.findall(r'render_template\([\'"](.*?)[\'"]', content)
            for m in matches:
                template_path = os.path.join(template_dir, m.replace('/', os.sep))
                if not os.path.exists(template_path):
                    print(f'Missing template: {m} in {file}')
