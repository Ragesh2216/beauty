import sys

try:
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # Part 1: Fix slides
    old_slides = '''                <!-- Slide 2 (Eyeliner) -->
                <div class="hero-slide" data-bg="#f4f0ec">
                    <div class="hero-col-visual">
                        <div class="hero-model-box slide-anim-up">
                            <img src="images/hero_model_eyeliner.png" alt="Model" class="hero-small-model" onerror="this.onerror=null;this.src='images/hero_model_lipstick.png'">
                        </div>
                    </div>
                    <div class="hero-col-content slide-anim-left">
                        <div class="hero-text-block">
                            <div class="subheading">Precision Defining</div>
                            <h1>Intense Black Liquid Liner</h1>
                            <p class="desc">Waterproof, smudge-proof, and effortlessly sharp wing every time.</p>
                            <div class="hero-actions">
                                <a href="shop.html" class="btn">Shop Now</a>
                    </div>
                    <div class="hero-col-content slide-anim-left">
                        <div class="hero-text-block">
                            <div class="subheading">Signature Scent</div>
                            <h1>Midnight Rose Eau de Parfum</h1>
                            <p class="desc">An intoxicating blend of dark florals and warm vanilla notes.</p>
                            <div class="hero-actions">
                                <a href="shop.html" class="btn">Shop Now</a>
                                <a href="shop.html" class="btn btn-outline">Explore Collection</a>
                            </div>
                        </div>
                    </div>
                </div>'''

    new_slides = '''                <!-- Slide 2 (Eyeliner) -->
                <div class="hero-slide" data-bg="#f4f0ec">
                    <div class="hero-col-visual">
                        <div class="hero-model-box slide-anim-up">
                            <img src="images/hero_model_eyeliner.png" alt="Model" class="hero-small-model" onerror="this.onerror=null;this.src='images/hero_model_lipstick.png'">
                        </div>
                    </div>
                    <div class="hero-col-content slide-anim-left">
                        <div class="hero-text-block">
                            <div class="subheading">Precision Defining</div>
                            <h1>Intense Black Liquid Liner</h1>
                            <p class="desc">Waterproof, smudge-proof, and effortlessly sharp wing every time.</p>
                            <div class="hero-actions">
                                <a href="shop.html" class="btn">Shop Now</a>
                                <a href="shop.html" class="btn btn-outline">Explore Collection</a>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Slide 3 (Perfume) -->
                <div class="hero-slide" data-bg="#f9f3f4">
                    <div class="hero-col-visual">
                        <div class="hero-model-box slide-anim-up">
                            <img src="images/hero_model_perfume.png" alt="Model" class="hero-small-model" onerror="this.onerror=null;this.src='images/hero_model_lipstick.png'">
                        </div>
                    </div>
                    <div class="hero-col-content slide-anim-left">
                        <div class="hero-text-block">
                            <div class="subheading">Signature Scent</div>
                            <h1>Midnight Rose Eau de Parfum</h1>
                            <p class="desc">An intoxicating blend of dark florals and warm vanilla notes.</p>
                            <div class="hero-actions">
                                <a href="shop.html" class="btn">Shop Now</a>
                                <a href="shop.html" class="btn btn-outline">Explore Collection</a>
                            </div>
                        </div>
                    </div>
                </div>'''

    html = html.replace('\r\n', '\n')
    old_slides = old_slides.replace('\r\n', '\n')
    new_slides = new_slides.replace('\r\n', '\n')

    if old_slides in html:
        html = html.replace(old_slides, new_slides)
        print('Slides fixed')
    else:
        print('Slides NOT found')

    # Part 2: Extract shop by category
    thumb_start_marker = '            <!-- Right Column Thumbnails -->'
    section_end_marker = '        </section>'
    
    idx_thumb_start = html.find(thumb_start_marker)
    if idx_thumb_start >= 0:
        idx_section_end = html.find(section_end_marker, idx_thumb_start)
        if idx_section_end >= 0:
            thumbs_section = html[idx_thumb_start:idx_section_end]
            
            idx_hero_thumbs = thumbs_section.find('                <div class="hero-thumbs">')
            if idx_hero_thumbs >= 0:
                shop_html = thumbs_section[idx_hero_thumbs:]
                idx_cat_grid = shop_html.find('                <div class="category-grid">')
                
                if idx_cat_grid >= 0:
                    grid_html = shop_html[idx_cat_grid:]
                    
                    new_hero_col = '''            <!-- Right Column Thumbnails -->
            <div class="hero-col-right">
                <div class="hero-thumbs">
                    <div class="hero-thumb active" data-index="0">
                        <img src="images/hero_thumb_lipstick.png" alt="Lipstick">
                    </div>
                    <div class="hero-thumb" data-index="1">
                        <img src="images/hero_thumb_eyeliner.png" alt="Eyeliner">
                    </div>
                    <div class="hero-thumb" data-index="2">
                        <img src="images/hero_thumb_perfume.png" alt="Perfume">
                    </div>
                    <div class="hero-thumb" data-index="3">
                        <img src="images/hero_thumb_foundation.png" alt="Foundation">
                    </div>
                </div>
            </div>'''

                    new_shop_section = f'''
        <!-- Shop By Category Section -->
        <section class="shop-categories section-padding" style="background-color: var(--color-bg);">
            <div class="container">
                <div class="section-header" data-aos="fade-up">
                    <h2>Shop by Category</h2>
                    <p>Curated collections for your unique beauty needs</p>
                </div>
{grid_html}
        </section>'''
                    
                    html = html[:idx_thumb_start] + new_hero_col + '\n        </section>\n' + new_shop_section + html[idx_section_end+len(section_end_marker):]
                    print('Shop by category fixed')
                else:
                    print('category-grid not found')
            else:
                print('hero-thumbs not found')
        else:
            print('section_end_marker not found')
    else:
        print('thumb_start_marker not found')

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('DONE')

except Exception as e:
    print('Error:', str(e))
