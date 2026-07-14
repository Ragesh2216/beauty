import re

file_path = 'c:/Users/SWETHA/Desktop/beauty/about.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# We need to fix the area around the nav-icons up to the Brand Values
# Since the nav is messed up:
#                 <div class="nav-icons">
#                     <span class="mobile-menu-btn"><i class="fa-solid fa-bars"></i></span>
#                 </div>
#             </nav>
# 46:                     <h3 style="margin-bottom: 15px; font-size: 1.8rem;">Our Mission</h3>

correct_nav_and_hero = """                <div class="nav-icons">
                    <span class="mobile-menu-btn"><i class="fa-solid fa-bars"></i></span>
                </div>
            </nav>
        </div>
    </header>

    <!-- Main Content Area -->
    <main style="padding-top: 80px;">
        
        <!-- Hero Banner -->
        <section class="page-hero" style="background: linear-gradient(rgba(46,46,46,0.6), rgba(46,46,46,0.6)), url('images/about_img_1.webp') center/cover; padding: 120px 0; text-align: center; color: #fff;&fm=webp&q=60">
            <div class="container" data-aos="fade-up">
                <h1 style="font-size: 3.5rem; margin-bottom: 20px; color: #fff;">About Stackly</h1>
                <p style="font-size: 1.2rem; max-width: 600px; margin: 0 auto;">Redefining luxury beauty through the power of nature and science.</p>
            </div>
        </section>

        <!-- Our Story -->
        <section class="section-padding about-story">
            <div class="container" style="display: flex; gap: var(--spacing-xl); align-items: center; flex-wrap: wrap;">
                <div class="story-img" style="flex: 1; min-width: 300px;" data-aos="fade-right">
                    <img loading="lazy" src="images/about_img_2.webp" alt="Our Story" style="width: 100%; height: auto; border-radius: 8px; box-shadow: 0 20px 40px rgba(0,0,0,0.1);" onerror="this.onerror=null;this.src='images/prod_serum.webp'">
                </div>
                <div class="story-content" style="flex: 1; min-width: 300px;" data-aos="fade-left">
                    <h2 style="font-size: 2.5rem; margin-bottom: var(--spacing-md); font-family: var(--font-heading);">Our Story</h2>
                    <p style="margin-bottom: var(--spacing-md); color: #555;">Founded in 2018, Stackly was born from a simple belief: that luxury skincare should not compromise on purity or ethics. What started as a small artisan lab has grown into a globally recognized brand.</p>
                    <p style="color: #555;">We source the finest organic ingredients from around the world, blending them with cutting-edge dermatological science to create formulas that truly transform your skin.</p>
                </div>
            </div>
        </section>

        <!-- Mission & Vision -->
        <section class="section-padding" style="background-color: #fff;">
            <div class="container" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: var(--spacing-xl);">
                <div class="mission-box" data-aos="fade-up" data-aos-delay="100" style="text-align: center; padding: var(--spacing-lg); border: 1px solid var(--color-beige);">
                    <i class="fa-solid fa-bullseye" style="font-size: 3rem; color: var(--color-rose-gold); margin-bottom: 20px;"></i>
                    <h3 style="margin-bottom: 15px; font-size: 1.8rem;">Our Mission</h3>"""

# Let's find the text from nav-icons up to Our Mission
pattern = re.compile(r'                <div class="nav-icons">\s*<span class="mobile-menu-btn"><i class="fa-solid fa-bars"></i></span>\s*</div>\s*</nav>\s*<h3 style="margin-bottom: 15px; font-size: 1.8rem;">Our Mission</h3>', re.DOTALL)
new_content = pattern.sub(correct_nav_and_hero, content)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)
    
print("about.html has been successfully restored.")
