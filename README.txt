DEC Crane – Statik Site

Kurulum: Bu klasörün İÇİNDEKİ tüm dosyaları hostinginizin kök klasörüne yükleyin.
- Sayfa adresleri eski siteyle aynıdır (/en/marine-winches/ahc-winches/ vb.).
- İletişim formu send.php ile çalışır (PHP gerekli; GitHub Pages'te çalışmaz).
- Görseller WebP'ye çevrilip küçültülmüştür. Fontlar: Saira (başlık) + Inter (metin), /fonts içinde.
- Yerelde test için VS Code Live Server veya 'npx serve' kullanın.

Dil desteği (TR / EN)
- İngilizce sayfalar /en/ altında, Türkçe sayfalar /tr/ altında. Ana sayfalar: / (EN) ve /tr/ (TR).
- TR adresleri orijinal sitedeki Türkçe adreslerle birebir aynıdır (/tr/guverte-vincleri/ahc-vinc/ vb.).
- Her sayfadaki TR / ENG bağlantısı, diğer dildeki karşılık sayfaya gider. hreflang etiketleri ve
  sitemap.xml her iki dili içerir.
- TR sayfaları EN sayfalardan üretilir: bir EN sayfayı değiştirdikten sonra depo kökünde
  "python3 _tools/i18n/build_tr.py ." çalıştırın. (_tools klasörü yayına çıkmaz.)
- İletişim formu dil bilgisini (lang=tr) gönderir; send.php yanıtları o dilde döner.
