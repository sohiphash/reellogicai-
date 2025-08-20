<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ReelLogic - منصة إنشاء الفيديوهات بالذكاء الاصطناعي</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        :root {
            --primary: #6a55fa;
            --primary-dark: #5643e0;
            --secondary: #ff4d85;
            --secondary-dark: #e03a72;
            --dark: #1e1c3a;
            --darker: #131228;
            --light: #f8f9fa;
            --lighter: #ffffff;
            --gray: #6c757d;
            --success: #2dde98;
            --warning: #ffcc00;
            --danger: #ff3960;
            --border-radius: 12px;
            --box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
            --transition: all 0.3s ease;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        body {
            background: linear-gradient(135deg, var(--darker) 0%, var(--dark) 100%);
            color: var(--light);
            min-height: 100vh;
            line-height: 1.6;
        }

        .container {
            width: 100%;
            max-width: 1400px;
            margin: 0 auto;
            padding: 0 20px;
        }

        /* Header Styles */
        header {
            background: rgba(30, 28, 58, 0.8);
            backdrop-filter: blur(10px);
            padding: 15px 0;
            position: sticky;
            top: 0;
            z-index: 100;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }

        .header-content {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .logo {
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 24px;
            font-weight: 700;
            color: var(--lighter);
        }

        .logo i {
            color: var(--secondary);
        }

        nav ul {
            display: flex;
            list-style: none;
            gap: 30px;
        }

        nav a {
            color: var(--light);
            text-decoration: none;
            font-weight: 500;
            transition: var(--transition);
            padding: 8px 15px;
            border-radius: var(--border-radius);
        }

        nav a:hover, nav a.active {
            background: rgba(106, 85, 250, 0.2);
            color: var(--primary);
        }

        .user-actions {
            display: flex;
            align-items: center;
            gap: 15px;
        }

        .btn {
            padding: 10px 20px;
            border-radius: var(--border-radius);
            border: none;
            font-weight: 600;
            cursor: pointer;
            transition: var(--transition);
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }

        .btn-primary {
            background: var(--primary);
            color: white;
        }

        .btn-primary:hover {
            background: var(--primary-dark);
            transform: translateY(-2px);
        }

        .btn-secondary {
            background: var(--secondary);
            color: white;
        }

        .btn-secondary:hover {
            background: var(--secondary-dark);
            transform: translateY(-2px);
        }

        .btn-outline {
            background: transparent;
            color: var(--light);
            border: 2px solid var(--primary);
        }

        .btn-outline:hover {
            background: var(--primary);
            color: white;
        }

        /* Hero Section */
        .hero {
            padding: 80px 0;
            text-align: center;
        }

        .hero h1 {
            font-size: 3.5rem;
            margin-bottom: 20px;
            background: linear-gradient(90deg, var(--primary) 0%, var(--secondary) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .hero p {
            font-size: 1.2rem;
            max-width: 700px;
            margin: 0 auto 40px;
            color: var(--light);
        }

        .hero-buttons {
            display: flex;
            justify-content: center;
            gap: 20px;
            margin-bottom: 50px;
        }

        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 30px;
            margin-top: 50px;
        }

        .feature-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: var(--border-radius);
            padding: 30px;
            text-align: center;
            transition: var(--transition);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }

        .feature-card:hover {
            transform: translateY(-10px);
            box-shadow: var(--box-shadow);
            border-color: var(--primary);
        }

        .feature-icon {
            width: 70px;
            height: 70px;
            background: rgba(106, 85, 250, 0.1);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 20px;
            font-size: 30px;
            color: var(--primary);
        }

        .feature-card h3 {
            font-size: 1.5rem;
            margin-bottom: 15px;
        }

        /* Dashboard Preview */
        .dashboard-preview {
            background: rgba(19, 18, 40, 0.5);
            border-radius: var(--border-radius);
            padding: 30px;
            margin: 50px 0;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }

        .dashboard-preview h2 {
            text-align: center;
            margin-bottom: 30px;
            font-size: 2rem;
        }

        .dashboard-tabs {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            overflow-x: auto;
        }

        .tab {
            padding: 12px 25px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: var(--border-radius);
            cursor: pointer;
            transition: var(--transition);
            white-space: nowrap;
        }

        .tab.active {
            background: var(--primary);
        }

        .tab-content {
            display: none;
        }

        .tab-content.active {
            display: block;
        }

        .video-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 20px;
        }

        .video-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: var(--border-radius);
            overflow: hidden;
            transition: var(--transition);
        }

        .video-card:hover {
            transform: translateY(-5px);
            box-shadow: var(--box-shadow);
        }

        .video-thumbnail {
            height: 160px;
            background: linear-gradient(45deg, var(--primary), var(--secondary));
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 40px;
            color: white;
        }

        .video-info {
            padding: 15px;
        }

        .video-info h4 {
            margin-bottom: 10px;
            font-size: 1.1rem;
        }

        .video-stats {
            display: flex;
            justify-content: space-between;
            color: var(--gray);
            font-size: 0.9rem;
        }

        /* Sound Library */
        .sound-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
            gap: 20px;
        }

        .sound-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: var(--border-radius);
            padding: 20px;
            text-align: center;
            transition: var(--transition);
        }

        .sound-card:hover {
            background: rgba(106, 85, 250, 0.2);
            transform: scale(1.03);
        }

        .sound-icon {
            font-size: 30px;
            color: var(--secondary);
            margin-bottom: 15px;
        }

        .sound-title {
            font-weight: 600;
            margin-bottom: 10px;
        }

        .sound-duration {
            color: var(--gray);
            font-size: 0.9rem;
            margin-bottom: 15px;
        }

        /* Pricing Section */
        .pricing {
            padding: 80px 0;
            text-align: center;
        }

        .pricing h2 {
            font-size: 2.5rem;
            margin-bottom: 20px;
        }

        .pricing-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 30px;
            margin-top: 50px;
        }

        .pricing-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: var(--border-radius);
            padding: 40px 30px;
            text-align: center;
            transition: var(--transition);
            border: 1px solid rgba(255, 255, 255, 0.1);
            position: relative;
            overflow: hidden;
        }

        .pricing-card.popular {
            border-color: var(--primary);
            transform: scale(1.05);
        }

        .pricing-card.popular::before {
            content: 'الأكثر شيوعاً';
            position: absolute;
            top: 15px;
            left: 15px;
            background: var(--primary);
            color: white;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: 600;
        }

        .price {
            font-size: 2.5rem;
            font-weight: 700;
            margin: 20px 0;
            color: var(--lighter);
        }

        .price span {
            font-size: 1rem;
            color: var(--gray);
        }

        .pricing-features {
            list-style: none;
            margin: 25px 0;
            text-align: right;
        }

        .pricing-features li {
            padding: 10px 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }

        .pricing-features li:last-child {
            border-bottom: none;
        }

        .pricing-features li i {
            color: var(--success);
            margin-left: 10px;
        }

        /* Footer */
        footer {
            background: var(--darker);
            padding: 60px 0 30px;
            margin-top: 80px;
        }

        .footer-content {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 40px;
        }

        .footer-column h3 {
            font-size: 1.2rem;
            margin-bottom: 20px;
            color: var(--lighter);
        }

        .footer-links {
            list-style: none;
        }

        .footer-links li {
            margin-bottom: 12px;
        }

        .footer-links a {
            color: var(--gray);
            text-decoration: none;
            transition: var(--transition);
        }

        .footer-links a:hover {
            color: var(--primary);
        }

        .social-links {
            display: flex;
            gap: 15px;
            margin-top: 20px;
        }

        .social-links a {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.1);
            display: flex;
            align-items: center;
            justify-content: center;
            color: var(--light);
            transition: var(--transition);
        }

        .social-links a:hover {
            background: var(--primary);
            transform: translateY(-3px);
        }

        .copyright {
            text-align: center;
            margin-top: 50px;
            padding-top: 20px;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
            color: var(--gray);
        }

        /* Responsive Design */
        @media (max-width: 992px) {
            .hero h1 {
                font-size: 2.8rem;
            }
            
            nav ul {
                gap: 15px;
            }
        }

        @media (max-width: 768px) {
            .header-content {
                flex-direction: column;
                gap: 20px;
            }
            
            .hero h1 {
                font-size: 2.2rem;
            }
            
            .hero-buttons {
                flex-direction: column;
                align-items: center;
            }
            
            .features {
                grid-template-columns: 1fr;
            }
            
            .dashboard-tabs {
                flex-wrap: wrap;
            }
        }

        @media (max-width: 576px) {
            .hero h1 {
                font-size: 1.8rem;
            }
            
            .hero p {
                font-size: 1rem;
            }
            
            .pricing-cards {
                grid-template-columns: 1fr;
            }
            
            .pricing-card.popular {
                transform: scale(1);
            }
        }
    </style>
</head>
<body>
    <!-- Header -->
    <header>
        <div class="container">
            <div class="header-content">
                <div class="logo">
                    <i class="fas fa-film"></i>
                    <span>ReelLogic</span>
                </div>
                
                <nav>
                    <ul>
                        <li><a href="#" class="active">الرئيسية</a></li>
                        <li><a href="#">إنشاء فيديو</a></li>
                        <li><a href="#">مكتبة الأصوات</a></li>
                        <li><a href="#">المكتبة</a></li>
                        <li><a href="#">الأسعار</a></li>
                    </ul>
                </nav>
                
                <div class="user-actions">
                    <button class="btn btn-outline">تسجيل الدخول</button>
                    <button class="btn btn-primary">ابدأ مجانًا</button>
                </div>
            </div>
        </div>
    </header>

    <!-- Hero Section -->
    <section class="hero">
        <div class="container">
            <h1>أنشئ فيديوهات احترافية بالذكاء الاصطناعي</h1>
            <p>منصة متكاملة لإنشاء وتحرير الفيديوهات بشكل تلقائي باستخدام أحدث تقنيات الذكاء الاصطناعي لمحتوى جذاب على جميع المنصات</p>
            
            <div class="hero-buttons">
                <button class="btn btn-secondary">جرب الآن مجانًا <i class="fas fa-arrow-left"></i></button>
                <button class="btn btn-outline">شاهد الميزات <i class="fas fa-play-circle"></i></button>
            </div>
            
            <div class="features">
                <div class="feature-card">
                    <div class="feature-icon">
                        <i class="fas fa-robot"></i>
                    </div>
                    <h3>ذكاء اصطناعي متقدم</h3>
                    <p>إنشاء فيديوهات تلقائية بمزامنة الشفاه واختيار المحتوى المناسب</p>
                </div>
                
                <div class="feature-card">
                    <div class="feature-icon">
                        <i class="fas fa-music"></i>
                    </div>
                    <h3>مكتبة أصوات شاملة</h3>
                    <p>مئات الأصوات والمؤثرات للاختيار منها مع ميزة المعاينة</p>
                </div>
                
                <div class="feature-card">
                    <div class="feature-icon">
                        <i class="fas fa-bolt"></i>
                    </div>
                    <h3>نشر تلقائي</h3>
                    <p>انشر فيديوهاتك على جميع المنصات الاجتماعية بنقرة واحدة</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Dashboard Preview -->
    <section class="dashboard-preview">
        <div class="container">
            <h2>لوحة التحكم الرئيسية</h2>
            
            <div class="dashboard-tabs">
                <div class="tab active">الفيديوهات</div>
                <div class="tab">الإحصائيات</div>
                <div class="tab">مكتبة الأصوات</div>
                <div class="tab">الوسائط</div>
                <div class="tab">الإعدادات</div>
            </div>
            
            <div class="tab-content active">
                <div class="video-grid">
                    <div class="video-card">
                        <div class="video-thumbnail">
                            <i class="fas fa-play-circle"></i>
                        </div>
                        <div class="video-info">
                            <h4>فيديو تيك توك</h4>
                            <div class="video-stats">
                                <span>2.5K مشاهدة</span>
                                <span>منذ يومين</span>
                            </div>
                        </div>
                    </div>
                    
                    <div class="video-card">
                        <div class="video-thumbnail">
                            <i class="fas fa-play-circle"></i>
                        </div>
                        <div class="video-info">
                            <h4>ريلز إنستجرام</h4>
                            <div class="video-stats">
                                <span>5.7K مشاهدة</span>
                                <span>منذ أسبوع</span>
                            </div>
                        </div>
                    </div>
                    
                    <div class="video-card">
                        <div class="video-thumbnail">
                            <i class="fas fa-play-circle"></i>
                        </div>
                        <div class="video-info">
                            <h4>فيديو يوتيوب</h4>
                            <div class="video-stats">
                                <span>10K مشاهدة</span>
                                <span>منذ 3 أيام</span>
                            </div>
                        </div>
                    </div>
                    
                    <div class="video-card">
                        <div class="video-thumbnail">
                            <i class="fas fa-play-circle"></i>
                        </div>
                        <div class="video-info">
                            <h4>مشروع جديد</h4>
                            <div class="video-stats">
                                <span>قيد التجهيز</span>
                                <span>اليوم</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            
            <div class="tab-content">
                <div class="sound-grid">
                    <div class="sound-card">
                        <div class="sound-icon">
                            <i class="fas fa-music"></i>
                        </div>
                        <div class="sound-title">صوت ترند TikTok</div>
                        <div class="sound-duration">0:30</div>
                        <button class="btn btn-outline">معاينة</button>
                    </div>
                    
                    <div class="sound-card">
                        <div class="sound-icon">
                            <i class="fas fa-volume-up"></i>
                        </div>
                        <div class="sound-title">مؤثرات خاصة</div>
                        <div class="sound-duration">0:15</div>
                        <button class="btn btn-outline">معاينة</button>
                    </div>
                    
                    <div class="sound-card">
                        <div class="sound-icon">
                            <i class="fas fa-microphone"></i>
                        </div>
                        <div class="sound-title">صوت عربي TTS</div>
                        <div class="sound-duration">1:20</div>
                        <button class="btn btn-outline">معاينة</button>
                    </div>
                    
                    <div class="sound-card">
                        <div class="sound-icon">
                            <i class="fas fa-globe"></i>
                        </div>
                        <div class="sound-title">صوت إنجليزي</div>
                        <div class="sound-duration">0:45</div>
                        <button class="btn btn-outline">معاينة</button>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Pricing Section -->
    <section class="pricing">
        <div class="container">
            <h2>خطط الأسعار</h2>
            <p>اختر الخطة المناسبة لاحتياجاتك وابدأ في إنشاء محتوى احترافي</p>
            
            <div class="pricing-cards">
                <div class="pricing-card">
                    <h3>الخطة المجانية</h3>
                    <div class="price">0$ <span>/شهر</span></div>
                    <p>ابدأ رحلتك مع إنشاء الفيديوهات</p>
                    <ul class="pricing-features">
                        <li><i class="fas fa-check"></i> 5 فيديوهات شهريًا</li>
                        <li><i class="fas fa-check"></i> 5 أصوات مجانية</li>
                        <li><i class="fas fa-check"></i> دقة قياسية (720p)</li>
                        <li><i class="fas fa-times"></i> لا يوجد دعم فني</li>
                        <li><i class="fas fa-times"></i> علامة مائية</li>
                    </ul>
                    <button class="btn btn-outline">ابدأ مجانًا</button>
                </div>
                
                <div class="pricing-card popular">
                    <h3>الخطة المميزة</h3>
                    <div class="price">15$ <span>/شهر</span></div>
                    <p>الأفضل للمحتوى الاحترافي</p>
                    <ul class="pricing-features">
                        <li><i class="fas fa-check"></i> فيديوهات غير محدودة</li>
                        <li><i class="fas fa-check"></i> 100+ صوت مميز</li>
                        <li><i class="fas fa-check"></i> دقة عالية (1080p)</li>
                        <li><i class="fas fa-check"></i> دعم فني سريع</li>
                        <li><i class="fas fa-check"></i> بدون علامة مائية</li>
                    </ul>
                    <button class="btn btn-primary">اشترك الآن</button>
                </div>
                
                <div class="pricing-card">
                    <h3>الخطة الاحترافية</h3>
                    <div class="price">30$ <span>/شهر</span></div>
                    <p>لمحترفي المحتوى والعلامات التجارية</p>
                    <ul class="pricing-features">
                        <li><i class="fas fa-check"></i> كل ميزات الخطة المميزة</li>
                        <li><i class="fas fa-check"></i> أولوية في الدعم الفني</li>
                        <li><i class="fas fa-check"></i> تحليلات متقدمة</li>
                        <li><i class="fas fa-check"></i> تصدير بدقة 4K</li>
                        <li><i class="fas fa-check"></i> فريق دعم مخصص</li>
                    </ul>
                    <button class="btn btn-outline">اشترك الآن</button>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer>
        <div class="container">
            <div class="footer-content">
                <div class="footer-column">
                    <h3>ReelLogic</h3>
                    <p>منصة رائدة في إنشاء الفيديوهات باستخدام الذكاء الاصطناعي لمحترفي المحتوى على منصات التواصل الاجتماعي</p>
                    <div class="social-links">
                        <a href="#"><i class="fab fa-twitter"></i></a>
                        <a href="#"><i class="fab fa-instagram"></i></a>
                        <a href="#"><i class="fab fa-youtube"></i></a>
                        <a href="#"><i class="fab fa-tiktok"></i></a>
                    </div>
                </div>
                
                <div class="footer-column">
                    <h3>روابط سريعة</h3>
                    <ul class="footer-links">
                        <li><a href="#">الرئيسية</a></li>
                        <li><a href="#">إنشاء فيديو</a></li>
                        <li><a href="#">مكتبة الأصوات</a></li>
                        <li><a href="#">المكتبة</a></li>
                        <li><a href="#">الأسعار</a></li>
                    </ul>
                </div>
                
                <div class="footer-column">
                    <h3>الدعم</h3>
                    <ul class="footer-links">
                        <li><a href="#">الأسئلة الشائعة</a></li>
                        <li><a href="#">تواصل معنا</a></li>
                        <li><a href="#">الشروط والأحكام</a></li>
                        <li><a href="#">سياسة الخصوصية</a></li>
                    </ul>
                </div>
                
                <div class="footer-column">
                    <h3>التواصل</h3>
                    <ul class="footer-links">
                        <li><i class="fas fa-envelope"></i> info@reellogic.com</li>
                        <li><i class="fas fa-phone"></i> +966 12 345 6789</li>
                        <li><i class="fas fa-map-marker-alt"></i> الرياض، السعودية</li>
                    </ul>
                </div>
            </div>
            
            <div class="copyright">
                <p>© 2023 ReelLogic. جميع الحقوق محفوظة</p>
            </div>
        </div>
    </footer>

    <script>
        // Tab switching functionality
        document.addEventListener('DOMContentLoaded', function() {
            const tabs = document.querySelectorAll('.tab');
            const tabContents = document.querySelectorAll('.tab-content');
            
            tabs.forEach(tab => {
                tab.addEventListener('click', () => {
                    // Remove active class from all tabs and contents
                    tabs.forEach(t => t.classList.remove('active'));
                    tabContents.forEach(c => c.classList.remove('active'));
                    
                    // Add active class to clicked tab
                    tab.classList.add('active');
                    
                    // Activate corresponding content (simplified for demo)
                    if (tab.textContent === 'مكتبة الأصوات') {
                        document.querySelectorAll('.tab-content')[1].classList.add('active');
                    } else {
                        document.querySelectorAll('.tab-content')[0].classList.add('active');
                    }
                });
            });
            
            // Simulate loading progress
            setTimeout(() => {
                document.querySelectorAll('.feature-card').forEach((card, index) => {
                    setTimeout(() => {
                        card.style.opacity = '1';
                        card.style.transform = 'translateY(0)';
                    }, index * 200);
                });
            }, 500);
        });
    </script>
</body>
</html>
