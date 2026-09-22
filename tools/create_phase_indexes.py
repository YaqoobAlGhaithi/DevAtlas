from pathlib import Path
root=Path(__file__).resolve().parents[1]
sections={
'foundation':('01 · التأسيس','ابدأ من الأدوات وبنية المشروع والتهيئة المحلية.','../docs/quick_start.html','البدء السريع'),
'design':('02 · التصميم','قرارات المعمارية، Clean Architecture، وBLoC.','../docs/architecture.html','المعمارية'),
'build':('03 · البناء','حوّل الحدود المعمارية إلى ميزات قابلة للتوسع.','../docs/feature_overview.html','دليل الميزات'),
'test':('04 · الاختبار','ابنِ الثقة عبر Unit وWidget وGolden وIntegration.','../docs/testing_overview.html','نظرة عامة على الاختبار'),
'deploy':('05 · الإطلاق','جهّز Android وiOS وWeb لدورة إصدار موثوقة.','../docs/deployment.html','النشر'),
'observe':('06 · المراقبة','راقب الأداء والأخطاء وسلوك الإنتاج.','../docs/observability.html','المراقبة'),
'optimize':('07 · التحسين','حسّن الذاكرة والحجم وزمن بدء التشغيل.','../docs/performance/README.html','الأداء'),
'secure':('08 · الحماية','أدر الأسرار والسياسات وحدود الثقة.','../docs/security_and_secrets.html','الأمان'),
'reference':('المرجع','ADRs والتغييرات والقرارات التي تحفظ سياق المشروع.','../docs/adr/README.html','سجل القرارات'),
'case-studies':('دراسات حالة','أمثلة عملية تربط الكود بالقرارات الهندسية.','../showcase/flutter-bloc-app.html','Flutter BLoC App'),
'learning-paths':('مسارات التعلم','مسارات مقترحة للانتقال من الأساسيات إلى الإنتاج.','../about.html','حول DevAtlas'),
'cookbook':('Cookbook','وصفات قصيرة قابلة لإعادة الاستخدام في مشاريع Flutter.','../docs/bloc_standards.html','معايير BLoC'),
'anti-patterns':('Anti-patterns','أنماط شائعة ترفع التعقيد والمخاطر بلا داعٍ.','../docs/clean_architecture.html','Clean Architecture'),
}
for slug,(eyebrow,lead,href,label) in sections.items():
    d=root/slug; d.mkdir(exist_ok=True)
    html=f'''<!doctype html><html lang="ar" dir="rtl" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{eyebrow} — DevAtlas</title><link rel="icon" href="../assets/favicon.svg"><link rel="stylesheet" href="../assets/styles.css"><link rel="stylesheet" href="../assets/docs.css"></head><body><header class="topbar"><a class="brand" href="../index.html"><span class="brand-mark">DA</span><span>DevAtlas</span></a><nav class="topnav"><a href="../index.html">الرئيسية</a><a href="../about.html">حول</a><a href="https://github.com/YaqoobAlGhaithi/DevAtlas">GitHub</a></nav><button class="icon-btn" data-theme-toggle>◐</button></header><main class="page-single"><div class="container-narrow"><header class="page-head"><span class="page-eyebrow">{eyebrow}</span><h1>{eyebrow.split(' · ')[-1]}</h1><p class="page-lead">{lead}</p></header><div class="card"><h2>بوابة القسم</h2><p>هذه الصفحة نقطة دخول مختصرة إلى محتوى القسم. استخدم الرابط التالي لقراءة المادة المرجعية المرتبطة.</p><p><a class="btn btn-primary" href="{href}">{label} ↗</a></p></div><div class="hero-cta"><a class="btn btn-ghost" href="../index.html">← العودة إلى DevAtlas</a></div></div></main><footer class="site-footer"><div class="site-footer-inner"><span>DevAtlas</span><span>{eyebrow}</span></div></footer><script src="../assets/app.js"></script></body></html>'''
    (d/'index.html').write_text(html,encoding='utf-8')
print(f'created {len(sections)} section indexes')
