import os
import re

directory = 'templates'
pattern = re.compile(r'\$(?!\{)')  # Match $ that is NOT followed by {

for root, dirs, files in os.walk(directory):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Replace $ with ₹
            new_content, count = pattern.subn('₹', content)
            
            if count > 0:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Replaced {count} occurrences in {filepath}")
