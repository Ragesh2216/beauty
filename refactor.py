import os
import re

DIR = r"c:\Users\SWETHA\Desktop\beauty"

# 1. Refactor main.js
main_js_path = os.path.join(DIR, 'assets', 'js', 'main.js')
if os.path.exists(main_js_path):
    with open(main_js_path, 'r', encoding='utf-8') as f:
        main_js = f.read()
    
    # Remove Mobile Menu Toggle from main.js
    main_js = re.sub(r'// 2\. Mobile Menu Toggle & Interactions.*?// 3\. Initialize AOS', '// 3. Initialize AOS', main_js, flags=re.DOTALL)
    
    # Remove everything from NEW GLOBAL ROUTING to HERO SLIDER LOGIC
    main_js = re.sub(r'// =============================================\s*//  NEW GLOBAL ROUTING.*?// =============================================\s*// HERO SLIDER LOGIC', '// =============================================\n// HERO SLIDER LOGIC', main_js, flags=re.DOTALL)
    
    with open(main_js_path, 'w', encoding='utf-8') as f:
        f.write(main_js)

# 2. Update all HTML files
html_files = [f for f in os.listdir(DIR) if f.endswith('.html')]
for file in html_files:
    file_path = os.path.join(DIR, file)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Add global-features.js before main.js
    if 'global-features.js' not in content:
        content = content.replace('<script src="assets/js/main.js"></script>', '<script src="assets/js/global-features.js"></script>\n    <script src="assets/js/main.js"></script>')
        # Fallback if main.js is not present
        if 'global-features.js' not in content:
            content = content.replace('</body>', '<script src="assets/js/global-features.js"></script>\n</body>')
            
    # Replace product.html with shop.html
    content = content.replace('href="product.html"', 'href="shop.html"')
    content = content.replace("href='product.html'", "href='shop.html'")
    
    # Remove existing Quick View Modal if present
    content = re.sub(r'<div class="qv-overlay".*?</div>\s*</div>\s*</div>', '', content, flags=re.DOTALL)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

# 3. Update CSS for mobile menu
style_css_path = os.path.join(DIR, 'assets', 'css', 'style.css')
if os.path.exists(style_css_path):
    with open(style_css_path, 'r', encoding='utf-8') as f:
        css = f.read()
    
    if '.no-scroll' not in css:
        css += '\n\nbody.no-scroll { overflow: hidden; }\n'
        
    # Responsive Fixes for tablet/mobile
    responsive_fixes = """
/* Auto-injected Responsive Fixes */
@media (max-width: 992px) {
    .premium-hero .container {
        flex-direction: column !important;
        text-align: center;
    }
    .hero-content {
        padding-top: 2rem;
    }
    .hero-visual {
        margin-top: 2rem;
    }
}
@media (max-width: 768px) {
    .nav-links {
        flex-direction: column;
    }
    .hero-content h1 {
        font-size: 2.5rem;
    }
    .qv-grid {
        grid-template-columns: 1fr !important;
    }
    .qv-modal {
        max-height: 90vh;
        overflow-y: auto;
    }
}
"""
    if 'Auto-injected Responsive Fixes' not in css:
        css += responsive_fixes

    with open(style_css_path, 'w', encoding='utf-8') as f:
        f.write(css)

print("Refactoring complete.")
