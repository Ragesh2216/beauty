import os
import glob
import re

# Read index.html
index_path = 'c:/Users/SWETHA/Desktop/beauty/index.html'
with open(index_path, 'r', encoding='utf-8') as f:
    index_content = f.read()

# Extract header
header_match = re.search(r'(<header>.*?</header>)', index_content, re.DOTALL)
if not header_match:
    print("Could not find <header> in index.html")
    exit(1)
header_html = header_match.group(1)

# Extract footer
footer_match = re.search(r'(<footer>.*?</footer>)', index_content, re.DOTALL)
if not footer_match:
    print("Could not find <footer> in index.html")
    exit(1)
footer_html = footer_match.group(1)

# Get all html files
html_files = glob.glob('c:/Users/SWETHA/Desktop/beauty/*.html')

for file_path in html_files:
    if file_path.endswith('index.html'):
        continue
        
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Replace header
    content = re.sub(r'<header>.*?</header>', header_html, content, flags=re.DOTALL)
    
    # Replace footer
    content = re.sub(r'<footer>.*?</footer>', footer_html, content, flags=re.DOTALL)
    
    # Ensure candy.css is linked
    if 'candy.css' not in content:
        # insert before </head>
        content = content.replace('</head>', '    <link rel="stylesheet" href="assets/css/candy.css">\n</head>')
        
    if content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {os.path.basename(file_path)}")
    else:
        print(f"No changes needed for {os.path.basename(file_path)}")

print("Done syncing header and footer across all pages.")
