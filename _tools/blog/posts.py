# -*- coding: utf-8 -*-
"""DEC Crane blog yazıları (TR + EN).
Gövde HTML'inde {L:<en-anahtar>} ürün sayfasına, {C} iletişim sayfasına bağlantı olur.
<h2> başlıklarına id otomatik verilir, içindekiler kutusu bunlardan üretilir."""

POSTS = [
# ------------------------------------------------------------------ 1
{
 "id": "winch", "date": "2026-11-10", "img": "uploads/content/default-slug_image_1_en_1745509090.webp",
 "tr": {
  "slug": "guverte-vinci-nasil-secilir", "cat": "Vinçler",
  "title": "Güverte Vinci Nasıl Seçilir? Kapasite, Tahrik ve Tambur Rehberi",
  "desc": "Manevra, çeki, zincir ırgatı veya tugger: doğru güverte vincini seçmek için çekme kapasitesi, tahrik tipi, tambur ve fren kriterlerini adım adım anlattık.",
  "excerpt": "Çekme kapasitesinden tambur kapasitesine, elektrik ile hidrolik tahrik arasındaki farktan klas onayına kadar doğru vinci seçmenin kriterleri.",
  "short": "Önce vincin <b>görevini</b> (demirleme, bağlama, çekme, yardımcı çekme) belirleyin. Ardından <b>nominal çekme kuvveti</b>, <b>halat hızı</b>, <b>tambur kapasitesi</b>, geminin enerji altyapısına uygun <b>tahrik tipi</b> ve <b>fren tutma kapasitesi</b> netleşince model seçimi kolaylaşır.",
  "body": """
<h2>1. Önce vincin görevini tanımlayın</h2>
<p>“Güverte vinci” tek bir ürün değil, farklı işler için tasarlanmış bir ailedir. Yanlış tipte bir vinç, kâğıt üzerinde yeterli kapasiteye sahip olsa bile sahada verimsiz çalışır.</p>
<ul>
<li><b>Zincir ırgatı (anchor windlass):</b> Demirin atılması ve toplanması için. Kaveleta (chainlifter) zincir çapına göre seçilir. DEC zincir ırgatları 12–81 mm zincir çapına uygundur.</li>
<li><b>Manevra (bağlama) vinci:</b> Rıhtıma yanaşma ve bağlama halatlarının yönetimi için. DEC modellerinde nominal çekme 5–40 ton, tambur kapasitesi halat çapına göre 1.350 metreye kadardır.</li>
<li><b>Çeki vinci (towing winch):</b> Römorkör ve açık deniz gemilerinde çekme operasyonları için; 5–250 ton SWL ve 4.500 metreye kadar halat kapasitesi.</li>
<li><b>Tugger vinci:</b> Güvertede yük çekme, sürükleme ve yardımcı işler için; 5–30 ton nominal çekme.</li>
</ul>
<p>Hangi tipe ihtiyacınız olduğunu netleştirmek için {L:marine-winches} sayfamızdaki ürün gruplarına göz atabilirsiniz.</p>

<h2>2. Çekme kuvveti ve halat hızını hesaplayın</h2>
<p>Vinç kataloglarındaki <b>nominal çekme kuvveti</b> genellikle tamburun <b>ilk sarım katında</b> verilir. Tambur doldukça efektif çap büyür; bu nedenle üst katlarda çekme kuvveti düşer, halat hızı artar. Hesap yaparken en olumsuz durumu, yani en dolu tamburu esas alın.</p>
<div class="note"><b>Bilmeniz iyi olur:</b> Bağlama vinçlerinde fren tutma kapasitesi, halatın kopma yükünün belirli bir oranına göre ayarlanır. Bu oran klas kuralları ve sektör kılavuzlarıyla belirlenir; halat değiştiğinde fren ayarının da kontrol edilmesi gerekir.</div>

<h2>3. Elektrik mi, hidrolik mi?</h2>
<table>
<thead><tr><th>Kriter</th><th>Elektrik tahrik</th><th>Hidrolik tahrik</th></tr></thead>
<tbody>
<tr><td>Altyapı</td><td>Gemi elektrik ağına doğrudan bağlanır</td><td>Hidrolik güç ünitesi (HPU) gerekir</td></tr>
<tr><td>Hassas kontrol</td><td>Frekans invertörüyle çok iyi</td><td>Oransal valflerle çok iyi</td></tr>
<tr><td>Yüksek kuvvet / kompakt boyut</td><td>Orta</td><td>Güçlü</td></tr>
<tr><td>Bakım</td><td>Daha az akışkan, daha temiz</td><td>Yağ ve filtre takibi gerekir</td></tr>
</tbody>
</table>
<p>Gemide zaten merkezi bir hidrolik sistem varsa hidrolik vinç ekonomik olur. Elektrikli gemilerde ve temiz güverte isteyen projelerde elektrik tahrik öne çıkar.</p>

<h2>4. Tambur, fren ve kavrama detayları</h2>
<ul class="check">
<li>Tek, çift veya bölünmüş (split) tambur ihtiyacı</li>
<li>Fenerlik (warping end) gerekip gerekmediği</li>
<li>Manuel ya da hidrolik kontrollü bant fren ve kavrama</li>
<li>Yivli veya Lebus tambur ile düzenli halat sarımı</li>
<li>Yerel kontrol paneli, kablosuz uzaktan kumanda veya köprüden kontrol</li>
</ul>

<h2>5. Klas onayı ve teslim süresi</h2>
<p>Vincin bağlı olduğu klas kuruluşunun (IACS üyeleri) kurallarına göre tasarlanması ve sertifikalandırılması, hem sörvey hem de sigorta açısından kritiktir. Sipariş öncesinde hangi sertifikaların teslimatla birlikte verileceğini netleştirin. Projeye özel ihtiyaçlarınız için {C} üzerinden teknik ekibimize ulaşabilirsiniz.</p>
""",
  "faq": [
   ("Manevra vinci ile çeki vinci arasındaki fark nedir?", "Manevra vinci geminin rıhtıma bağlanması için halat gerginliğini yönetir; çeki vinci ise başka bir gemiyi veya yapıyı çekmek için çok daha yüksek kuvvet ve uzun halat kapasitesiyle tasarlanır."),
   ("Nominal çekme kuvveti hangi katta ölçülür?", "Genellikle tamburun ilk sarım katında verilir. Üst katlarda efektif çap büyüdüğü için çekme kuvveti azalır."),
   ("Vincin halat kapasitesi nasıl belirlenir?", "Tambur ölçüleri ve halat çapına göre hesaplanır. Aynı tambur daha ince halatla daha uzun halat alır."),
  ],
 },
 "en": {
  "slug": "marine-winch-selection-guide", "cat": "Winches",
  "title": "How to Choose a Marine Winch: Capacity, Drive and Drum Guide",
  "desc": "Mooring, towing, anchor windlass or tugger: a step-by-step guide to choosing the right marine winch by pull, drive type, drum capacity and brakes.",
  "excerpt": "From rated pull to drum capacity, electric vs hydraulic drive and class approval: the criteria for choosing the right deck winch.",
  "short": "Start with the winch's <b>duty</b> (anchoring, mooring, towing, tugging). Once the <b>rated pull</b>, <b>line speed</b>, <b>drum capacity</b>, a <b>drive type</b> that fits the vessel's power system and the <b>brake holding capacity</b> are clear, choosing a model is straightforward.",
  "body": """
<h2>1. Define the winch's duty first</h2>
<p>“Deck winch” is not a single product but a family of machines designed for different jobs. The wrong type will be inefficient on deck even if its rated capacity looks sufficient on paper.</p>
<ul>
<li><b>Anchor windlass:</b> for letting go and heaving the anchor. The chainlifter is matched to the chain size. DEC windlasses suit chain diameters from 12 to 81 mm.</li>
<li><b>Mooring winch:</b> for berthing and managing mooring lines. DEC models offer 5–40 t rated pull and up to 1,350 m of rope depending on diameter.</li>
<li><b>Towing winch:</b> for towing operations on tugs and offshore vessels; 5–250 t SWL and up to 4,500 m of wire.</li>
<li><b>Tugger winch:</b> for pulling, dragging and auxiliary deck work; 5–30 t rated pull.</li>
</ul>
<p>See the product groups on our {L:marine-winches} page to narrow down the type you need.</p>

<h2>2. Calculate pull and line speed</h2>
<p>The <b>rated pull</b> in winch catalogues is usually given on the <b>first layer</b> of the drum. As the drum fills, the effective diameter grows, so pull decreases and line speed increases on the upper layers. Always size for the worst case: a full drum.</p>
<div class="note"><b>Good to know:</b> On mooring winches the brake holding capacity is set as a proportion of the rope's breaking load. That proportion comes from class rules and industry guidelines, and the brake setting should be checked whenever the rope is replaced.</div>

<h2>3. Electric or hydraulic?</h2>
<table>
<thead><tr><th>Criterion</th><th>Electric drive</th><th>Hydraulic drive</th></tr></thead>
<tbody>
<tr><td>Infrastructure</td><td>Connects directly to the ship's electrical network</td><td>Requires a hydraulic power unit (HPU)</td></tr>
<tr><td>Fine control</td><td>Very good with a frequency inverter</td><td>Very good with proportional valves</td></tr>
<tr><td>High force / compact size</td><td>Moderate</td><td>Strong</td></tr>
<tr><td>Maintenance</td><td>Fewer fluids, cleaner deck</td><td>Oil and filter monitoring needed</td></tr>
</tbody>
</table>
<p>If the vessel already has a central hydraulic system, a hydraulic winch is economical. Electric drive stands out on electric vessels and projects that want a clean deck.</p>

<h2>4. Drum, brake and clutch details</h2>
<ul class="check">
<li>Single, double or split drum</li>
<li>Whether a warping end is required</li>
<li>Manually or hydraulically operated band brake and clutch</li>
<li>Grooved or Lebus drum for orderly spooling</li>
<li>Local control panel, wireless remote or bridge control</li>
</ul>

<h2>5. Class approval and lead time</h2>
<p>Designing and certifying the winch to the rules of the vessel's classification society (IACS members) is critical for both surveys and insurance. Confirm before ordering which certificates will be supplied with delivery. For project-specific needs, reach our technical team via {C}.</p>
""",
  "faq": [
   ("What is the difference between a mooring winch and a towing winch?", "A mooring winch manages line tension to keep the vessel at the berth; a towing winch is built to pull another vessel or structure, with much higher force and longer wire capacity."),
   ("On which layer is rated pull measured?", "Usually on the first layer of the drum. On upper layers the effective diameter is larger, so the available pull is lower."),
   ("How is a winch's rope capacity determined?", "It is calculated from the drum dimensions and the rope diameter. The same drum holds more length with a thinner rope."),
  ],
 },
},
# ------------------------------------------------------------------ 2
{
 "id": "cranes", "date": "2026-11-14", "img": "uploads/content/default-slug_image_1_en_1745505519.webp",
 "tr": {
  "slug": "katlanir-teleskopik-sabit-bomlu-kreyn-farki", "cat": "Kreynler",
  "title": "Katlanır, Teleskopik ve Sabit Bomlu Kreyn: Hangisi Ne Zaman Seçilir?",
  "desc": "Güverte kreyni seçerken bom tipi belirleyicidir. Katlanır (knuckle), teleskopik ve sabit bomlu kreynlerin farklarını kapasite, erişim ve alan açısından karşılaştırdık.",
  "excerpt": "Erişim mesafesi, güverte alanı ve yük kontrolü açısından üç bom tipinin karşılaştırması ve hangi uygulamaya hangisinin uyduğu.",
  "short": "<b>Sabit bomlu</b> kreyn basit, sağlam ve ekonomiktir. <b>Katlanır (knuckle) bomlu</b> kreyn dar alanda hassas konumlandırma ve kompakt istif sağlar. <b>Teleskopik</b> kreyn ise uzun erişimi az yer kaplayarak sunar. Seçimi; yük, erişim, güverte alanı ve deniz durumu belirler.",
  "body": """
<h2>1. Üç bom tipine kısa bakış</h2>
<table>
<thead><tr><th>Tip</th><th>DEC kapasite aralığı</th><th>Erişim</th><th>Öne çıkan özellik</th></tr></thead>
<tbody>
<tr><td>Sabit bomlu</td><td>1–100 t</td><td>4–50 m</td><td>Basit yapı, yüksek dayanım, düşük bakım</td></tr>
<tr><td>Katlanır (knuckle) bomlu</td><td>2–100 t</td><td>8–45 m</td><td>Mafsallı bom, hassas yerleştirme, az salınım</td></tr>
<tr><td>Teleskopik bomlu</td><td>1–50 t</td><td>3–45 m</td><td>Uzayıp kısalan bom, kompakt istif</td></tr>
</tbody>
</table>

<h2>2. Sabit bomlu kreyn: sağlam ve ekonomik</h2>
<p>{L:marine-cranes/stiff-boom-crane} servis, hortum taşıma, ikmal ve konteyner elleçleme gibi işlerde yaygın olarak kullanılır. Az hareketli parça içerdiği için bakım ihtiyacı düşüktür ve zorlu koşullarda güvenilirdir. Dezavantajı, kullanılmadığında bomun daha fazla yer kaplamasıdır.</p>

<h2>3. Katlanır bomlu kreyn: dar alanda hassasiyet</h2>
<p>{L:marine-cranes/knuckle-boom-crane} mafsallı yapısı sayesinde yükü güverteye çok yaklaştırabilir ve dar alanlarda hassas konumlandırma yapar. Halat boyu kısaldığı için yük salınımı azalır; bu, rüzgar enerjisi platformlarında ve gemiden gemiye transferde önemli bir güvenlik avantajıdır. Ayrıca aynı erişime sahip luffing jib kreynlere göre çok daha az istif alanı ister.</p>
<div class="note"><b>Genel kural:</b> Güverte alanı kısıtlıysa ve yükün hassas bir noktaya bırakılması gerekiyorsa katlanır bom; geniş alanda basit, tekrarlı kaldırma yapılıyorsa sabit bom genellikle daha mantıklıdır.</div>

<h2>4. Teleskopik kreyn: uzun erişim, kompakt istif</h2>
<p>{L:marine-cranes/telescopic-boom-crane} bomunu uzatıp kısaltarak farklı mesafelere çalışır ve kullanılmadığında kısa bir boya iner. Liman, servis gemisi ve platform uygulamalarında, uzun erişimin gerektiği ama güvertenin dar olduğu durumlarda tercih edilir.</p>

<h2>5. Seçim yaparken sorulacak sorular</h2>
<ul class="check">
<li>En ağır yük ve bu yükün en uzak hangi mesafede kaldırılacağı</li>
<li>Kreynin kullanılmadığında ne kadar alan kaplayabileceği</li>
<li>Çalışılacak deniz durumu; aktif dalga sönümleme (AHC) gerekip gerekmediği</li>
<li>Personel kaldırma (man-riding) veya tehlikeli bölge (ATEX) sertifikası ihtiyacı</li>
<li>Elektro-hidrolik tahrik, kapalı kabin, uzaktan kumanda gibi opsiyonlar</li>
</ul>
<p>Tüm kreyn modellerimizi {L:marine-cranes} sayfasında inceleyebilirsiniz.</p>
""",
  "faq": [
   ("Katlanır bomlu kreynin en büyük avantajı nedir?", "Dar alanda hassas yük konumlandırma ve kısa halat boyu sayesinde azalan yük salınımıdır. Kullanılmadığında da kompakt şekilde katlanır."),
   ("Teleskopik ve sabit bomlu kreyn aynı işi yapabilir mi?", "Birçok servis işinde evet. Fark, teleskopik kreynin farklı erişimlere uyum sağlaması ve daha kompakt istif edilmesidir."),
   ("Açık denizde hangi kreyn tercih edilir?", "Deniz durumuna ve işe bağlıdır. Hassas yerleştirme ve az salınım gerekiyorsa katlanır bomlu, derin su işlerinde ise AHC özellikli kreynler öne çıkar."),
  ],
 },
 "en": {
  "slug": "knuckle-vs-telescopic-vs-stiff-boom-crane", "cat": "Cranes",
  "title": "Knuckle, Telescopic or Stiff Boom Crane: Which One and When?",
  "desc": "The boom type shapes every marine crane decision. We compare knuckle boom, telescopic and stiff boom cranes by capacity, outreach and deck space.",
  "excerpt": "A comparison of the three boom types by outreach, deck space and load control, and which application suits each one.",
  "short": "A <b>stiff boom</b> crane is simple, robust and economical. A <b>knuckle boom</b> crane gives precise placement in tight spaces and compact stowage. A <b>telescopic</b> crane offers long outreach with a small footprint. Load, outreach, deck space and sea state decide the choice.",
  "body": """
<h2>1. The three boom types at a glance</h2>
<table>
<thead><tr><th>Type</th><th>DEC capacity range</th><th>Outreach</th><th>Key feature</th></tr></thead>
<tbody>
<tr><td>Stiff boom</td><td>1–100 t</td><td>4–50 m</td><td>Simple structure, high strength, low maintenance</td></tr>
<tr><td>Knuckle boom</td><td>2–100 t</td><td>8–45 m</td><td>Articulated boom, precise placement, less swing</td></tr>
<tr><td>Telescopic boom</td><td>1–50 t</td><td>3–45 m</td><td>Extending boom, compact stowage</td></tr>
</tbody>
</table>

<h2>2. Stiff boom crane: robust and economical</h2>
<p>A {L:marine-cranes/stiff-boom-crane} is widely used for service, hose handling, provision and container handling. With few moving parts it needs little maintenance and stays reliable in harsh conditions. Its drawback is that the boom takes more space when stowed.</p>

<h2>3. Knuckle boom crane: precision in tight spaces</h2>
<p>Thanks to its articulated boom, a {L:marine-cranes/knuckle-boom-crane} can bring the load very close to the deck and place it precisely in confined areas. The shorter rope reduces load swing, a real safety advantage on wind energy platforms and in ship-to-ship transfers. It also needs far less stowage space than a luffing jib crane with the same outreach.</p>
<div class="note"><b>Rule of thumb:</b> if deck space is limited and the load must land on an exact spot, choose a knuckle boom; for simple, repetitive lifts on an open deck a stiff boom is usually the more sensible choice.</div>

<h2>4. Telescopic crane: long outreach, compact stowage</h2>
<p>A {L:marine-cranes/telescopic-boom-crane} extends and retracts its boom to work at different distances and folds down to a short length when not in use. It is preferred in ports, on service vessels and platforms where long outreach is needed but the deck is narrow.</p>

<h2>5. Questions to ask before choosing</h2>
<ul class="check">
<li>The heaviest load and the furthest radius it must be lifted at</li>
<li>How much space the crane may occupy when stowed</li>
<li>The operating sea state, and whether active heave compensation (AHC) is needed</li>
<li>Whether man-riding or hazardous zone (ATEX) certification is required</li>
<li>Options such as electro-hydraulic drive, enclosed cabin and remote control</li>
</ul>
<p>Browse all our crane models on the {L:marine-cranes} page.</p>
""",
  "faq": [
   ("What is the main advantage of a knuckle boom crane?", "Precise load placement in tight spaces and less load swing thanks to the shorter rope. It also folds compactly when not in use."),
   ("Can telescopic and stiff boom cranes do the same job?", "For many service tasks, yes. The difference is that a telescopic crane adapts to different outreaches and stows more compactly."),
   ("Which crane is preferred offshore?", "It depends on the sea state and the job. Knuckle booms suit precise placement with little swing; AHC cranes stand out for deep-water work."),
  ],
 },
},
# ------------------------------------------------------------------ 3
{
 "id": "ahc", "date": "2026-11-18", "img": "uploads/content/default-slug_image_1_en_1745504617.webp",
 "tr": {
  "slug": "aktif-dalga-sonumleme-ahc-nedir", "cat": "Teknoloji",
  "title": "Aktif Dalga Sönümleme (AHC) Nedir, Nasıl Çalışır?",
  "desc": "Aktif dalga sönümleme (AHC), geminin dalgayla inip kalkmasına rağmen yükü sabit tutar. MRU, kontrol sistemi ve vinç birlikte nasıl çalışır, anlattık.",
  "excerpt": "Gemi dalgayla hareket ederken yükü deniz tabanına göre sabit tutan AHC teknolojisinin çalışma prensibi, pasif sistemlerden farkı ve kullanım alanları.",
  "short": "AHC, geminin dalga kaynaklı dikey hareketini (heave) bir <b>hareket referans ünitesi (MRU)</b> ile gerçek zamanlı ölçer ve vinç tamburunu tam ters yönde döndürerek bu hareketi telafi eder. Böylece yük, deniz tabanına veya sabit bir yapıya göre <b>neredeyse sabit</b> bir yükseklikte kalır.",
  "body": """
<h2>1. Sorun: gemi hareket eder, yük de onunla</h2>
<p>Dalgalar gemiyi sürekli yukarı aşağı hareket ettirir. Bir yükü deniz tabanına, su altı yapısına veya başka bir platforma indirirken bu hareket doğrudan yüke geçer. Sonuç; sert oturmalar, halat yüklerinde ani artışlar ve hassas ekipmanlarda hasar riskidir.</p>

<h2>2. AHC nasıl çalışır?</h2>
<ol>
<li><b>Ölçüm:</b> MRU (Motion Reference Unit), geminin dikey hareketini ve ivmesini sürekli ölçer.</li>
<li><b>Hesaplama:</b> Kontrol sistemi, yükün olması gereken konumu ile geminin hareketini karşılaştırır.</li>
<li><b>Telafi:</b> Vinç, gemi yükseldiğinde halat bırakır, alçaldığında halat toplar. Bu sayede yükün dikey konumu sabit kalır.</li>
</ol>
<p>Bu döngü saniyede defalarca tekrarlanır. Bu nedenle tahrik sisteminin hızlı ve hassas tepki vermesi gerekir. DEC {L:marine-winches/ahc-winches} kapalı devre hidrolik tahrik kullanır.</p>
<div class="note"><b>Bilmeniz iyi olur:</b> Pasif dalga sönümleme sistemleri, bir yay veya akümülatör gibi davranarak darbeleri yumuşatır ama hareketi ölçüp aktif olarak telafi etmez. AHC ise enerji harcayarak hareketi bilinçli şekilde karşılar ve çok daha hassas sonuç verir.</div>

<h2>3. Nerelerde kullanılır?</h2>
<ul>
<li>Su altı ekipmanlarının (ROV, AUV) indirilip alınması</li>
<li>Deniz tabanına ekipman yerleştirme ve kurulum işleri</li>
<li>Derin su araştırmaları ve açık deniz petrol/gaz operasyonları</li>
<li>Gemiden platforma veya gemiden gemiye hassas yük transferi</li>
</ul>

<h2>4. DEC'in AHC çözümleri</h2>
<table>
<thead><tr><th>Ürün</th><th>Kapasite</th><th>Halat</th></tr></thead>
<tbody>
<tr><td>AHC vinç</td><td>5–50 t SWL</td><td>4.500 metreye kadar</td></tr>
<tr><td>AHC katlanır bomlu kreyn</td><td>Tek halatla 15–70 t, çift halatla 140 t</td><td>Ana vinçte 4.500 metreye kadar</td></tr>
</tbody>
</table>
<p>AHC katlanır bomlu kreynlerimiz hakkında detaylar için {L:marine-cranes/ahc-knuckle-boom-crane} sayfasına göz atabilirsiniz.</p>

<h2>5. AHC'li sistem seçerken dikkat edilecekler</h2>
<ul class="check">
<li>Çalışılacak en yüksek deniz durumu ve beklenen dikey hareket genliği</li>
<li>Su derinliği ve buna göre gereken halat uzunluğu</li>
<li>Sabit gerilim (constant tension) ve render modu ihtiyacı</li>
<li>Splash zone geçişleri için özel mod gerekip gerekmediği</li>
<li>Uzaktan servis ve veri indirme imkânı</li>
</ul>
""",
  "faq": [
   ("AHC ile sabit gerilim (constant tension) aynı şey mi?", "Hayır. Sabit gerilim halattaki çekme kuvvetini sabit tutar; AHC ise yükün konumunu sabit tutar. Birçok sistemde ikisi de mod olarak bulunur."),
   ("MRU nedir?", "Motion Reference Unit, geminin hareketlerini ve ivmesini ölçen sensör ünitesidir. AHC sistemi bu verilerle çalışır."),
   ("AHC her deniz durumunda çalışır mı?", "Her sistemin tasarlandığı bir deniz durumu ve hareket aralığı vardır. Bu sınırlar proje aşamasında belirlenir."),
  ],
 },
 "en": {
  "slug": "what-is-active-heave-compensation", "cat": "Technology",
  "title": "What Is Active Heave Compensation (AHC) and How Does It Work?",
  "desc": "Active heave compensation keeps a load steady while the vessel rises and falls with the waves. Here is how the MRU, control system and winch work together.",
  "excerpt": "How AHC keeps a load steady relative to the seabed while the vessel moves with the waves, how it differs from passive systems and where it is used.",
  "short": "AHC measures the vessel's wave-induced vertical motion (heave) in real time with a <b>motion reference unit (MRU)</b> and turns the winch drum in exactly the opposite direction to cancel it. The load stays at an <b>almost constant</b> height relative to the seabed or a fixed structure.",
  "body": """
<h2>1. The problem: the ship moves, and so does the load</h2>
<p>Waves constantly move a vessel up and down. When a load is lowered to the seabed, a subsea structure or another platform, that motion passes straight to the load. The result is hard landings, sudden peaks in rope load and a risk of damage to sensitive equipment.</p>

<h2>2. How does AHC work?</h2>
<ol>
<li><b>Measure:</b> the MRU (Motion Reference Unit) continuously measures the vessel's vertical motion and acceleration.</li>
<li><b>Calculate:</b> the control system compares where the load should be with how the vessel is moving.</li>
<li><b>Compensate:</b> the winch pays out rope as the vessel rises and hauls in as it falls, so the load's vertical position stays constant.</li>
</ol>
<p>This loop repeats many times per second, so the drive must respond quickly and precisely. DEC {L:marine-winches/ahc-winches} use a closed-loop hydraulic drive.</p>
<div class="note"><b>Good to know:</b> passive heave compensation behaves like a spring or accumulator, softening shocks without measuring and actively cancelling the motion. AHC spends energy to counter the motion deliberately and gives far more precise results.</div>

<h2>3. Where is it used?</h2>
<ul>
<li>Launch and recovery of subsea vehicles (ROV, AUV)</li>
<li>Placing equipment on the seabed and installation work</li>
<li>Deep-water research and offshore oil and gas operations</li>
<li>Precise load transfer from ship to platform or ship to ship</li>
</ul>

<h2>4. DEC's AHC solutions</h2>
<table>
<thead><tr><th>Product</th><th>Capacity</th><th>Rope</th></tr></thead>
<tbody>
<tr><td>AHC winch</td><td>5–50 t SWL</td><td>Up to 4,500 m</td></tr>
<tr><td>AHC knuckle boom crane</td><td>15–70 t single fall, 140 t double fall</td><td>Up to 4,500 m on the main winch</td></tr>
</tbody>
</table>
<p>For details of our AHC knuckle boom cranes, see the {L:marine-cranes/ahc-knuckle-boom-crane} page.</p>

<h2>5. What to check when choosing an AHC system</h2>
<ul class="check">
<li>The highest operating sea state and the expected heave amplitude</li>
<li>Water depth and the rope length it requires</li>
<li>Whether constant tension and render modes are needed</li>
<li>Whether a dedicated splash zone mode is required</li>
<li>Remote service and data download capability</li>
</ul>
""",
  "faq": [
   ("Is AHC the same as constant tension?", "No. Constant tension keeps the pulling force in the rope constant; AHC keeps the load's position constant. Many systems offer both as modes."),
   ("What is an MRU?", "A Motion Reference Unit is the sensor package that measures the vessel's motions and accelerations. The AHC system works from this data."),
   ("Does AHC work in any sea state?", "Every system is designed for a specific sea state and motion range. Those limits are set during the project phase."),
  ],
 },
},
# ------------------------------------------------------------------ 4
{
 "id": "lsa", "date": "2026-11-21", "img": "uploads/content/default-slug_image_1_en_1745502346.webp",
 "tr": {
  "slug": "can-kurtarma-mataforasi-bakimi-solas", "cat": "Can Kurtarma",
  "title": "Can Kurtarma Mataforalarında Bakım ve Test: SOLAS'a Göre Kontrol Takvimi",
  "desc": "Serbest düşme ve kurtarma botu mataforalarında haftalık, aylık, yıllık ve beş yıllık kontroller neleri kapsar? SOLAS ve LSA gerekliliklerini sade bir dille özetledik.",
  "excerpt": "Filika ve kurtarma botu mataforalarının haftalık, aylık, yıllık ve beş yıllık kontrolleri: neye bakılır, kim yapar ve neden önemlidir.",
  "short": "SOLAS, can kurtarma araçları ve indirme donanımları için <b>düzenli görsel kontroller</b>, <b>yıllık detaylı inceleme</b> ve <b>beş yılda bir kapsamlı inceleme ile yük testi</b> öngörür. Yıllık ve beş yıllık işler, üretici veya onaylı servis sağlayıcı tarafından yapılmalı ve kayıt altına alınmalıdır.",
  "body": """
<h2>1. Neden bu kadar önemli?</h2>
<p>Mataforalar yılın büyük kısmında beklemede durur, ama ihtiyaç duyulduğunda ilk denemede kusursuz çalışmak zorundadır. Tuzlu hava, titreşim ve uzun süre hareketsiz kalma; frenler, halatlar ve hidrolik sistem üzerinde fark edilmeden etki eder. Bu nedenle uluslararası kurallar bakım ve testi belirli aralıklara bağlar.</p>

<h2>2. Kontrol takvimi</h2>
<table>
<thead><tr><th>Sıklık</th><th>Kapsam</th><th>Kim yapar</th></tr></thead>
<tbody>
<tr><td>Haftalık</td><td>Görsel kontrol, indirme donanımının hazır durumda olduğunun teyidi</td><td>Gemi personeli</td></tr>
<tr><td>Aylık</td><td>Kontrol listesine göre detaylı muayene, tatbikat</td><td>Gemi personeli</td></tr>
<tr><td>Yıllık</td><td>Matafora, vinç ve serbest bırakma donanımının detaylı incelemesi ve fonksiyon testleri</td><td>Üretici veya onaylı servis</td></tr>
<tr><td>Beş yıllık</td><td>Vinç frenlerinin sökülerek kontrolü, kapsamlı inceleme ve yük testi</td><td>Üretici veya onaylı servis</td></tr>
</tbody>
</table>
<div class="note"><b>Bilmeniz iyi olur:</b> Tam kapsam ve test yükleri; geminin bayrak devleti, klas kuruluşu ve ilgili IMO kararlarına göre belirlenir. Kesin gereklilikler için geminizin klas ve bayrak kurallarını esas alın.</div>

<h2>3. Kontrollerde nelere bakılır?</h2>
<ul class="check">
<li>Halat ve tel halat: aşınma, kopuk tel, korozyon ve son kullanma tarihi</li>
<li>Fren sistemi: fren balatası, tutma kapasitesi ve serbest bırakma mekanizması</li>
<li>Hidrolik sistem: kaçak, yağ seviyesi ve akümülatör basıncı</li>
<li>Yapısal parçalar: çatlak, deformasyon ve cıvata sıkılıkları</li>
<li>Limit switch'ler ve acil durum fonksiyonları</li>
<li>Elektrik motoru, starter paneli ve kablolar</li>
</ul>

<h2>4. DEC mataforalarının bakımı kolaylaştıran özellikleri</h2>
<p>{L:life-saving-systems/freefall-davits} MED sertifikalıdır ve 55 kN SWL ile hidrolik geri alma sunar. Montajlı ve test edilmiş olarak teslim edilebildikleri için tersanedeki kurulum ve devreye alma işleri kısalır. {L:life-saving-systems/life-raft-rescue-boat-slewing-davits} ise güç kaybında akümülatörde depolanan enerjiyle 320 dereceye kadar dönebilir ve yerçekimiyle indirme yapar.</p>

<h2>5. Kayıtlar ve servis ağı</h2>
<p>Her kontrolün tarih, kapsam ve sonuçlarıyla kayıt altına alınması, sörveylerde ve liman devleti kontrollerinde ilk istenen belgedir. DEC, 20'den fazla ülkede yetkili servis ağıyla periyodik bakım ve testlerde destek sağlar. Servis talepleriniz için {C} sayfasından bize ulaşabilirsiniz.</p>
""",
  "faq": [
   ("Yıllık matafora kontrolünü gemi personeli yapabilir mi?", "Haftalık ve aylık kontroller gemi personeli tarafından yapılır. Yıllık ve beş yıllık kapsamlı inceleme ve testler ise üretici veya onaylı servis sağlayıcı tarafından yapılmalıdır."),
   ("Beş yıllık testte ne yapılır?", "Vinç frenleri sökülerek kontrol edilir, kapsamlı inceleme yapılır ve donanım yük testine tabi tutulur."),
   ("MED sertifikası ne anlama gelir?", "Marine Equipment Directive sertifikası, ekipmanın Avrupa denizcilik ekipmanı direktifine uygunluğunu gösterir ve uluslararası kabul görür."),
  ],
 },
 "en": {
  "slug": "lifeboat-davit-maintenance-solas", "cat": "Life Saving",
  "title": "Lifeboat Davit Maintenance and Testing: A SOLAS Inspection Schedule",
  "desc": "What do weekly, monthly, annual and five-yearly checks cover on freefall and rescue boat davits? A plain-language summary of SOLAS and LSA requirements.",
  "excerpt": "Weekly, monthly, annual and five-yearly checks on lifeboat and rescue boat davits: what is inspected, who does it and why it matters.",
  "short": "SOLAS requires <b>regular visual inspections</b>, an <b>annual thorough examination</b> and a <b>five-yearly thorough examination with load testing</b> for survival craft and their launching appliances. Annual and five-yearly work must be carried out by the manufacturer or an authorised service provider and recorded.",
  "body": """
<h2>1. Why it matters so much</h2>
<p>Davits sit idle for most of the year, but when they are needed they must work perfectly the first time. Salt air, vibration and long periods without use quietly affect brakes, ropes and hydraulics. That is why international rules tie maintenance and testing to fixed intervals.</p>

<h2>2. Inspection schedule</h2>
<table>
<thead><tr><th>Interval</th><th>Scope</th><th>Who does it</th></tr></thead>
<tbody>
<tr><td>Weekly</td><td>Visual inspection, confirming the launching appliance is ready for use</td><td>Ship's crew</td></tr>
<tr><td>Monthly</td><td>Detailed inspection against a checklist, drills</td><td>Ship's crew</td></tr>
<tr><td>Annual</td><td>Thorough examination and function tests of davit, winch and release gear</td><td>Manufacturer or authorised service</td></tr>
<tr><td>Five-yearly</td><td>Winch brakes dismantled and inspected, thorough examination and load test</td><td>Manufacturer or authorised service</td></tr>
</tbody>
</table>
<div class="note"><b>Good to know:</b> the exact scope and test loads depend on the vessel's flag state, classification society and the relevant IMO resolutions. Always follow your vessel's class and flag requirements for the precise obligations.</div>

<h2>3. What is checked?</h2>
<ul class="check">
<li>Falls and wire rope: wear, broken wires, corrosion and replacement date</li>
<li>Brake system: brake lining, holding capacity and release mechanism</li>
<li>Hydraulics: leaks, oil level and accumulator pressure</li>
<li>Structure: cracks, deformation and bolt tightness</li>
<li>Limit switches and emergency functions</li>
<li>Electric motor, starter panel and cabling</li>
</ul>

<h2>4. DEC davit features that make maintenance easier</h2>
<p>Our {L:life-saving-systems/freefall-davits} are MED certified, rated at 55 kN SWL and use hydraulic recovery. Because they can be delivered fully assembled and tested, installation and commissioning time at the shipyard is shorter. Our {L:life-saving-systems/life-raft-rescue-boat-slewing-davits} can slew up to 320 degrees on energy stored in the accumulator during a blackout and lower by gravity.</p>

<h2>5. Records and service network</h2>
<p>A record of every inspection, with date, scope and results, is the first thing surveyors and port state control ask for. DEC supports periodic maintenance and testing through an authorised service network in more than 20 countries. Reach us via {C} for service requests.</p>
""",
  "faq": [
   ("Can the crew carry out the annual davit inspection?", "Weekly and monthly checks are done by the crew. Annual and five-yearly thorough examinations and tests must be done by the manufacturer or an authorised service provider."),
   ("What happens at the five-yearly test?", "The winch brakes are dismantled and inspected, a thorough examination is carried out and the equipment is load tested."),
   ("What does MED certification mean?", "Marine Equipment Directive certification shows the equipment complies with the European marine equipment directive and is recognised internationally."),
  ],
 },
},
# ------------------------------------------------------------------ 5
{
 "id": "thruster", "date": "2026-11-25", "img": "uploads/content/default-slug_image_1_en_1745830812.webp",
 "tr": {
  "slug": "tunel-itici-bas-pervane-secimi", "cat": "Sevk Sistemleri",
  "title": "Tünel İtici (Baş Pervane) Seçimi: Güç, İtki ve Montaj",
  "desc": "Baş ve kıç pervane seçiminde itki ihtiyacı, motor gücü, tünel konumu ve tahrik tipi nasıl belirlenir? Gemi, römorkör ve yatlar için pratik rehber.",
  "excerpt": "Rüzgâr ve akıntıya karşı yeterli yanal itkiyi sağlayacak tünel iticiyi seçmek için dikkate alınacak kriterler ve sık yapılan hatalar.",
  "short": "Tünel itici seçimi, geminin <b>rüzgâr ve akıntıya maruz kalan yan alanından</b> ve hedeflenen manevra koşullarından doğan <b>yanal itki ihtiyacıyla</b> başlar. Bu ihtiyaca göre pervane çapı ve motor gücü belirlenir; tünelin <b>yeterince derinde</b> konumlanması verimi doğrudan etkiler.",
  "body": """
<h2>1. Tünel itici ne işe yarar?</h2>
<p>Tünel iticiler (baş pervane, kıç pervane veya enine itici), gemiye yana doğru itki vererek rıhtıma yanaşmayı ve liman manevralarını kolaylaştırır. Dinamik konumlandırma (DP) sistemlerinde ise açık deniz destek gemilerinin konum sabitleme kabiliyetini artırır.</p>

<h2>2. İtki ihtiyacını belirleyen faktörler</h2>
<ul>
<li><b>Rüzgâr alanı:</b> Su üstündeki yan profil ne kadar büyükse, rüzgâra karşı gereken itki o kadar artar.</li>
<li><b>Su altı yan alanı ve akıntı:</b> Akıntıya karşı manevra gerekiyorsa su altı profili de hesaba katılır.</li>
<li><b>Gemi tipi ve operasyon:</b> Sık liman manevrası yapan feribot ile DP gerektiren açık deniz gemisinin ihtiyaçları çok farklıdır.</li>
<li><b>Hedef koşullar:</b> İticinin hangi rüzgâr hızına kadar gemiyi tek başına döndürebilmesi istendiği netleştirilmelidir.</li>
</ul>
<div class="note"><b>Genel kural:</b> İtki hesabı tahmin üzerine değil, geminin gerçek profil ölçüleri ve hedef rüzgâr/akıntı koşulları üzerine yapılmalıdır. Ön boyutlandırma için teknik ekibimize gemi verilerini göndermeniz yeterlidir.</div>

<h2>3. Güç, çap ve itki aralıkları</h2>
<table>
<thead><tr><th>Parametre</th><th>DEC tünel itici aralığı</th></tr></thead>
<tbody>
<tr><td>Motor gücü</td><td>22–500 kW</td></tr>
<tr><td>Pervane çapı</td><td>440–1.400 mm</td></tr>
<tr><td>İtki</td><td>2,6–70 kN</td></tr>
<tr><td>Pervane</td><td>4 kanatlı, sabit hatveli; Cu1 veya Cu3</td></tr>
<tr><td>Tahrik</td><td>Elektrik veya hidrolik</td></tr>
</tbody>
</table>

<h2>4. Montajda sık yapılan hatalar</h2>
<ul class="check">
<li>Tüneli su hattına çok yakın yerleştirmek: pervane hava emer, itki düşer ve gürültü artar.</li>
<li>Tünel girişlerini keskin bırakmak: yuvarlatılmış ağızlar verimi artırır.</li>
<li>Tünel boyunu ve takviye elemanlarını sonradan düşünmek: tasarım aşamasında netleşmelidir.</li>
<li>Kontrol panellerinin yerini planlamamak: kaptan köşkü ve iskele/sancak kanat panelleri baştan düşünülmelidir.</li>
</ul>

<h2>5. Bakım ve servis</h2>
<p>DEC tünel iticileri, kendi geliştirdiğimiz sızdırmazlık sistemi sayesinde düşük bakım maliyetiyle çalışır. Devreye alma ve start-up sürecinde teknik servis desteği veriyoruz. Ürün detayları için {L:thrusters/tunnel-thrusters-1} sayfasına, teklif için {C} sayfasına göz atabilirsiniz.</p>
""",
  "faq": [
   ("Baş pervane ile kıç pervane arasındaki fark nedir?", "İkisi de aynı prensiple yanal itki üretir; fark, geminin pruvasında mı kıçında mı konumlandıklarıdır. Birlikte kullanıldıklarında gemi yerinde dönebilir veya yana kayabilir."),
   ("Elektrikli mi hidrolik tünel itici mi seçilmeli?", "Gemide yeterli elektrik kapasitesi varsa elektrikli, merkezi hidrolik sistem varsa hidrolik tahrik genellikle daha ekonomiktir."),
   ("Tünel itici yatlarda kullanılır mı?", "Evet. DEC, gemiler ve römorkörlerin yanı sıra mega yatlar için de baş ve kıç pervaneler üretir."),
  ],
 },
 "en": {
  "slug": "how-to-size-a-tunnel-thruster", "cat": "Propulsion",
  "title": "Choosing a Tunnel Thruster: Power, Thrust and Installation",
  "desc": "How are thrust demand, motor power, tunnel position and drive type decided for bow and stern thrusters? A practical guide for ships, tugs and yachts.",
  "excerpt": "The criteria for choosing a tunnel thruster with enough side thrust against wind and current, and the most common installation mistakes.",
  "short": "Choosing a tunnel thruster starts with the <b>side thrust demand</b> created by the vessel's <b>lateral area exposed to wind and current</b> and the target manoeuvring conditions. Propeller diameter and motor power follow from that demand, and placing the tunnel <b>deep enough</b> directly affects efficiency.",
  "body": """
<h2>1. What does a tunnel thruster do?</h2>
<p>Tunnel thrusters (bow thrusters, stern thrusters or transverse thrusters) give the vessel sideways thrust, making berthing and harbour manoeuvres easier. In dynamic positioning (DP) systems they improve the station-keeping ability of offshore support vessels.</p>

<h2>2. Factors that set the thrust demand</h2>
<ul>
<li><b>Wind area:</b> the larger the lateral profile above water, the more thrust is needed against wind.</li>
<li><b>Underwater lateral area and current:</b> if manoeuvring against current is required, the underwater profile counts too.</li>
<li><b>Vessel type and operation:</b> a ferry that berths several times a day and a DP offshore vessel have very different needs.</li>
<li><b>Target conditions:</b> define the wind speed up to which the thruster alone should be able to turn the vessel.</li>
</ul>
<div class="note"><b>Rule of thumb:</b> base the thrust calculation on the vessel's real profile dimensions and target wind and current conditions, not on estimates. For preliminary sizing, simply send the vessel data to our technical team.</div>

<h2>3. Power, diameter and thrust ranges</h2>
<table>
<thead><tr><th>Parameter</th><th>DEC tunnel thruster range</th></tr></thead>
<tbody>
<tr><td>Motor power</td><td>22–500 kW</td></tr>
<tr><td>Propeller diameter</td><td>440–1,400 mm</td></tr>
<tr><td>Thrust</td><td>2.6–70 kN</td></tr>
<tr><td>Propeller</td><td>4-blade, fixed pitch; Cu1 or Cu3</td></tr>
<tr><td>Drive</td><td>Electric or hydraulic</td></tr>
</tbody>
</table>

<h2>4. Common installation mistakes</h2>
<ul class="check">
<li>Placing the tunnel too close to the waterline: the propeller draws air, thrust drops and noise rises.</li>
<li>Leaving sharp tunnel openings: rounded inlets improve efficiency.</li>
<li>Thinking about tunnel length and reinforcement late: settle them at the design stage.</li>
<li>Not planning control panel locations: bridge and port/starboard wing panels should be planned from the start.</li>
</ul>

<h2>5. Maintenance and service</h2>
<p>DEC tunnel thrusters run at low maintenance cost thanks to our in-house sealing system, and we provide technical service for commissioning and start-up. See the {L:thrusters/tunnel-thrusters-1} page for product details and {C} for a quotation.</p>
""",
  "faq": [
   ("What is the difference between a bow and a stern thruster?", "Both create side thrust on the same principle; the difference is whether they sit at the bow or the stern. Used together they let the vessel turn on the spot or move sideways."),
   ("Should I choose an electric or a hydraulic tunnel thruster?", "If the vessel has enough electrical capacity, electric drive is usually more economical; if it has a central hydraulic system, hydraulic drive often is."),
   ("Are tunnel thrusters used on yachts?", "Yes. Besides ships and tugs, DEC builds bow and stern thrusters for mega yachts."),
  ],
 },
},
# ------------------------------------------------------------------ 6
{
 "id": "maint", "date": "2026-11-28", "img": "uploads/content/default-slug_image_1_en_1745506270.webp",
 "tr": {
  "slug": "guverte-ekipmanlari-bakim-kontrol-listesi", "cat": "Bakım",
  "title": "Güverte Kreyn ve Vinçleri İçin Periyodik Bakım Kontrol Listesi",
  "desc": "Güverte kreynleri ve vinçlerinde günlük, aylık ve yıllık bakım adımları: hidrolik, halat, fren, döner tabla ve güvenlik fonksiyonları için pratik kontrol listesi.",
  "excerpt": "Arıza riskini ve plansız duruşları azaltmak için kreyn ve vinçlerde günlük, aylık ve yıllık yapılması gereken kontroller tek listede.",
  "short": "Güverte ekipmanlarında bakımın üç katmanı vardır: <b>her kullanım öncesi</b> hızlı kontroller, <b>aylık</b> detaylı muayene ve <b>yıllık</b> kapsamlı inceleme ile yük testleri. En çok arıza; <b>hidrolik yağ kirliliği</b>, <b>halat aşınması</b> ve <b>ihmal edilen yağlama</b> kaynaklıdır.",
  "body": """
<h2>1. Neden plana bağlı bakım?</h2>
<p>Deniz ortamı; tuz, nem, titreşim ve sıcaklık farklarıyla ekipmanı karada olduğundan çok daha hızlı yıpratır. Plansız bir arıza, gemiyi limanda bekletmek ya da bir açık deniz operasyonunu durdurmak demektir. Düzenli bakım hem güvenliği artırır hem de toplam işletme maliyetini düşürür.</p>

<h2>2. Her kullanım öncesi</h2>
<ul class="check">
<li>Hidrolik yağ seviyesi ve görünür kaçak kontrolü</li>
<li>Halatın tambura düzgün sarıldığının ve hasarsız olduğunun kontrolü</li>
<li>Kanca, emniyet mandalı ve fırdöndünün durumu</li>
<li>Acil stop ve limit switch'lerin çalıştığının teyidi</li>
<li>Kumanda kollarının ve uzaktan kumandanın serbestçe çalışması</li>
</ul>

<h2>3. Aylık kontroller</h2>
<ul class="check">
<li>Tel halatın tüm boyunca muayenesi ve yağlanması</li>
<li>Makaralar (sheave), pimler ve burçların aşınma kontrolü</li>
<li>Döner tabla (slewing bearing) gresleme</li>
<li>Fren balatası ve kavrama ayarının kontrolü</li>
<li>Hidrolik hortumlarda çatlak, şişme ve sürtünme izleri</li>
<li>Elektrik panelleri, kablo girişleri ve topraklama</li>
</ul>
<div class="note"><b>Bilmeniz iyi olur:</b> Hidrolik arızaların büyük kısmı yağ kirliliğinden kaynaklanır. Filtre değişim aralıklarına uymak ve belirli aralıklarla yağ analizi yaptırmak, pompa ve valf arızalarını önlemenin en ucuz yoludur.</div>

<h2>4. Yıllık kontroller ve testler</h2>
<table>
<thead><tr><th>Bileşen</th><th>Yapılacak iş</th></tr></thead>
<tbody>
<tr><td>Yapı</td><td>Kaynak ve bom bağlantılarında çatlak kontrolü, cıvata tork kontrolü</td></tr>
<tr><td>Döner tabla</td><td>Boşluk (tilt) ölçümü ve cıvata kontrolü</td></tr>
<tr><td>Hidrolik</td><td>Yağ analizi, filtre değişimi, emniyet valfi ayarlarının teyidi</td></tr>
<tr><td>Halat</td><td>Detaylı muayene, gerekiyorsa değişim</td></tr>
<tr><td>Güvenlik</td><td>Aşırı yük koruması (MOPS/AOPS), limit ve acil fonksiyon testleri</td></tr>
<tr><td>Sertifikasyon</td><td>Klas veya yetkili kuruluş tarafından periyodik inceleme ve yük testi</td></tr>
</tbody>
</table>

<h2>5. Kayıt tutun, yedek parçayı planlayın</h2>
<p>Her bakımın tarihi, yapılan iş ve değiştirilen parçalarla kayıt altına alınması, hem sörveylerde hem de arıza teşhisinde büyük kolaylık sağlar. Kritik yedek parçaları (filtreler, contalar, fren balataları) gemide bulundurmak duruş süresini kısaltır. DEC; eğitim, teknik destek, yedek parça ve satış sonrası hizmet sunar. {L:marine-cranes} ve {L:marine-winches} için bakım desteği almak üzere {C} sayfasından bize ulaşabilirsiniz.</p>
""",
  "faq": [
   ("Tel halat ne zaman değiştirilmelidir?", "Kopuk tel sayısı, çap kaybı, korozyon veya ezilme gibi bulgular ilgili standart ve üretici kriterlerini aştığında değiştirilmelidir. Muayene sonuçları kayıt altına alınmalıdır."),
   ("Hidrolik yağ ne sıklıkla değiştirilir?", "Kullanım yoğunluğuna ve yağ analizi sonuçlarına bağlıdır. Analiz, değişimi takvime değil yağın gerçek durumuna göre planlamayı sağlar."),
   ("Kreyn yük testini kim yapar?", "Periyodik yük testleri klas kuruluşu veya yetkili bir kuruluşun gözetiminde yapılır ve belgelenir."),
  ],
 },
 "en": {
  "slug": "deck-machinery-maintenance-checklist", "cat": "Maintenance",
  "title": "Periodic Maintenance Checklist for Marine Cranes and Winches",
  "desc": "Daily, monthly and annual maintenance steps for marine cranes and deck winches: a practical checklist for hydraulics, wire rope, brakes, slewing bearing and safety.",
  "excerpt": "The daily, monthly and annual checks for cranes and winches in one list, to cut the risk of failure and unplanned downtime.",
  "short": "Deck machinery maintenance has three layers: quick checks <b>before every use</b>, a detailed <b>monthly</b> inspection and an <b>annual</b> thorough examination with load testing. Most failures come from <b>contaminated hydraulic oil</b>, <b>wire rope wear</b> and <b>neglected lubrication</b>.",
  "body": """
<h2>1. Why planned maintenance?</h2>
<p>With salt, humidity, vibration and temperature swings, the marine environment wears equipment far faster than on land. An unplanned failure means a vessel waiting in port or an offshore operation coming to a halt. Regular maintenance improves safety and lowers the total cost of operation.</p>

<h2>2. Before every use</h2>
<ul class="check">
<li>Hydraulic oil level and visible leaks</li>
<li>Rope spooled evenly on the drum and free of damage</li>
<li>Condition of hook, safety latch and swivel</li>
<li>Emergency stop and limit switches working</li>
<li>Control levers and remote control moving freely</li>
</ul>

<h2>3. Monthly checks</h2>
<ul class="check">
<li>Inspect and lubricate the wire rope along its full length</li>
<li>Check sheaves, pins and bushings for wear</li>
<li>Grease the slewing bearing</li>
<li>Check brake lining and clutch adjustment</li>
<li>Look for cracks, bulges and chafing on hydraulic hoses</li>
<li>Electrical panels, cable glands and earthing</li>
</ul>
<div class="note"><b>Good to know:</b> most hydraulic failures start with contaminated oil. Keeping to filter change intervals and taking regular oil samples is the cheapest way to prevent pump and valve failures.</div>

<h2>4. Annual checks and tests</h2>
<table>
<thead><tr><th>Component</th><th>Task</th></tr></thead>
<tbody>
<tr><td>Structure</td><td>Crack inspection of welds and boom connections, bolt torque check</td></tr>
<tr><td>Slewing bearing</td><td>Tilt (play) measurement and bolt check</td></tr>
<tr><td>Hydraulics</td><td>Oil analysis, filter change, relief valve settings confirmed</td></tr>
<tr><td>Rope</td><td>Detailed inspection, replacement if needed</td></tr>
<tr><td>Safety</td><td>Overload protection (MOPS/AOPS), limit and emergency function tests</td></tr>
<tr><td>Certification</td><td>Periodic examination and load test by class or an authorised body</td></tr>
</tbody>
</table>

<h2>5. Keep records, plan spare parts</h2>
<p>Recording every job with its date, scope and replaced parts makes surveys and fault diagnosis much easier. Keeping critical spares on board (filters, seals, brake linings) shortens downtime. DEC provides training, technical support, spare parts and after-sales service. For maintenance support on {L:marine-cranes} and {L:marine-winches}, contact us via {C}.</p>
""",
  "faq": [
   ("When should wire rope be replaced?", "When findings such as broken wires, loss of diameter, corrosion or crushing exceed the relevant standard and manufacturer criteria. Inspection results should be recorded."),
   ("How often should hydraulic oil be changed?", "It depends on usage and oil analysis results. Analysis lets you plan changes on the oil's actual condition rather than the calendar."),
   ("Who carries out crane load tests?", "Periodic load tests are carried out under the supervision of the classification society or an authorised body, and documented."),
  ],
 },
},
]
