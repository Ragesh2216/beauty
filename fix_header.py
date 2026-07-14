import os
import glob

html_files = glob.glob('c:/Users/SWETHA/Desktop/beauty/*.html')
for file_path in html_files:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if '<li><a href="signup.html">Signup</a></li>' not in content:
        # We find the login link and append signup after it
        content = content.replace('<li><a href="login.html">Login</a></li>', '<li><a href="login.html">Login</a></li>\n                    <li><a href="signup.html">Signup</a></li>')
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated header in {os.path.basename(file_path)}")
