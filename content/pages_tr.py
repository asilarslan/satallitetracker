# Türkçe içerik sayfaları — satallitetracker.com (OrbitGrid: Satellite Tracker, Android).
# Uygulama bilgileri yalnızca PAGES_SPEC.md'deki listeden. Uydurma puan, indirme sayısı veya fiyat yok.

PAGES = [
dict(key="iss", kind="k1", lang="tr", path="/tr/uydular/iss/",
     title="ISS Nerede Şimdi? Uluslararası Uzay İstasyonu Canlı Takip",
     desc="ISS şu an nerede? Uluslararası Uzay İstasyonu'nu canlı haritada takip et, Türkiye'den ne zaman görüleceğini öğren: irtifa, hız, yörünge ve gözlem ipuçları.",
     h1="ISS nerede şimdi? Uluslararası Uzay İstasyonu'nu takip et",
     intro="Uluslararası Uzay İstasyonu yaklaşık 420 km yükseklikte, kabaca 92 dakikada bir Dünya'nın çevresini dolaşıyor. Gökyüzündeki en parlak yapay cisimlerden biri ve Türkiye'nin her yerinden çıplak gözle görülebiliyor.",
     facts=[("Yörünge", "LEO, yaklaşık 420 km"), ("Yörünge süresi", "yaklaşık 92 dk"), ("Eğim", "51,6°"), ("Fırlatma", "1998 (ilk modül)"), ("İşletenler", "NASA, Roscosmos, ESA, JAXA, CSA")],
     shot="1_live",
     body="""<h2>ISS nedir?</h2>
<p>Uluslararası Uzay İstasyonu (ISS), ABD, Rusya, Avrupa, Japonya ve Kanada'nın uzay ajanslarının ortaklaşa işlettiği, insanlı bir araştırma istasyonudur. İlk modülü Zarya 1998'de fırlatıldı; 2000'den bu yana istasyonda kesintisiz olarak mürettebat bulunuyor. Bir futbol sahası büyüklüğündeki güneş panelleri, ISS'i gece gökyüzünde Venüs'ten sonra en parlak cisimlerden biri yapar. 2024'te Türkiye'nin ilk astronotu Alper Gezeravcı da Ax-3 göreviyle ISS'te kalmıştı.</p>
<h2>ISS ne kadar hızlı ve yüksekte?</h2>
<p>İstasyon yaklaşık 420 km irtifada, saniyede yaklaşık 7,7 km hızla ilerler. Bu hızla bir turu kabaca 92 dakikada tamamlar ve günde yaklaşık 15,5 kez Dünya'nın çevresini dolaşır. Atmosferin ince üst katmanları istasyonu yavaş yavaş frenlediği için irtifa zamanla düşer; düzenli motor ateşlemeleriyle yeniden yükseltilir. Bu yüzden ISS'in konumunu güvenilir biçimde hesaplamak için taze yörünge verisi gerekir.</p>
<h2>ISS Türkiye'den görülür mü?</h2>
<p>Evet. ISS'in yörünge eğimi 51,6° olduğu için yer izi kabaca 51,6° kuzey ve güney enlemleri arasında kalır. Türkiye yaklaşık 36° ile 42° kuzey arasında yer aldığından İstanbul'dan Hakkari'ye kadar her ilden düzenli olarak görülebilir. Görünür geçişler gruplar hâlinde gelir: birkaç gün boyunca akşamları, sonra bir süre sabah erken saatlerde, arada da hiç görünmediği dönemler olur.</p>
<h3>ISS'i çıplak gözle görmek için</h3>
<ol class="checks">
<li><b>Alacakaranlığı bekle</b> Gün batımından sonraki ya da gün doğumundan önceki saatler en uygunudur; sen karanlıktayken istasyon hâlâ güneş ışığında olmalı.</li>
<li><b>Geçiş tahminine bak</b> Bulunduğun yer için geçişin saatini, hangi yönden doğacağını ve en fazla ne kadar yükseleceğini öğren.</li>
<li><b>Sabit ışığı ara</b> ISS yanıp sönmez; batı tarafından doğup birkaç dakika içinde gökyüzünü düzgünce geçen parlak, beyazımsı bir noktadır.</li>
<li><b>Sönmesine şaşırma</b> İstasyon Dünya'nın gölgesine girince gökyüzünün ortasında birkaç saniyede kaybolabilir.</li>
</ol>
<h2>ISS'i canlı haritada takip etmek</h2>
<p>ISS'in şu an nerede olduğunu görmenin en kolay yolu canlı bir uydu haritasıdır. OrbitGrid, CelesTrak'ın yayımladığı yörünge elemanlarından ISS'in konumunu SGP4 modeliyle her karede yeniden hesaplar. İstasyona dokunduğunda yer izini, irtifasını, hızını, yörünge elemanlarını ve verinin ne kadar eski olduğunu görürsün. OrbitGrid Pro ile yerdeki bir nokta için görünür geçişleri yön, yükseklik açısı ve mesafeyle birlikte tahmin edebilir, Türkiye'nin 81 ilinden hangisinin üzerinden ne zaman geçtiğini analiz edebilirsin.</p>
<h2>Yer izi neden her turda kayar?</h2>
<p>ISS bir turu tamamlarken Dünya da kendi ekseni etrafında döner. Bu yüzden her yeni turda yer izi yaklaşık 23° batıya kayar ve istasyon art arda farklı bölgelerin üzerinden geçer. Haritada gördüğün sinüs biçimli çizgi bu yüzden oluşur. Aynı ilin üzerinden geçiş saatleri de günden güne değişir; bunu elle hesaplamak zordur, tahmin araçları bu işi senin yerine yapar.</p>
<p>Unutma: tüm konum ve geçiş bilgileri, herkese açık yörünge verisinden yapılan tahminlerdir. Bir manevradan sonra eski veri birkaç dakikaya varan zaman kaymalarına yol açabilir; bu yüzden geçişten önce verinin güncel olduğundan emin olmak iyi bir alışkanlıktır.</p>""",
     faq=[("ISS şu an nerede?", "ISS sürekli hareket ediyor ve 92 dakikada bir Dünya'yı dolaşıyor. Anlık konumunu görmek için CelesTrak verisini kullanan canlı bir uydu haritası en pratik yoldur."),
          ("ISS'i dürbünsüz görebilir miyim?", "Evet. Uygun bir geçişte ISS çıplak gözle kolayca görülen, yanıp sönmeyen parlak bir noktadır. Dürbün gerekmez."),
          ("ISS bir geçişte ne kadar görünür kalır?", "Genellikle birkaç dakika. Yüksek bir geçişte ufuktan ufka 5-6 dakika sürebilir; Dünya'nın gölgesine girerse daha erken kaybolur."),
          ("ISS neden her gece görünmüyor?", "Görünür bir geçiş için istasyonun senin üzerinden alacakaranlıkta geçmesi ve güneş ışığında olması gerekir. Bu koşullar yalnızca belirli dönemlerde bir araya gelir.")],
     related=["tiangong", "see-satellites-tonight", "satellite-pass-prediction"]),

dict(key="starlink", kind="k1", lang="tr", path="/tr/uydular/starlink/",
     title="Starlink Uyduları: Gökyüzünde Canlı Takip ve Gözlem",
     desc="Starlink uyduları gökyüzünde nasıl görünür? SpaceX'in internet takımyıldızını canlı haritada takip et; yörünge, irtifa, Starlink treni ve Türkiye'den gözlem.",
     h1="Starlink uyduları: gökyüzünde nasıl takip edilir?",
     intro="Starlink, SpaceX'in alçak Dünya yörüngesindeki binlerce uydudan oluşan uydu internet takımyıldızıdır. Uydular çoğunlukla 550 km civarında uçar ve yeni fırlatılanlar gökyüzünde dizi hâlinde görülebilir.",
     facts=[("Yörünge", "LEO, çoğunlukla yaklaşık 340-570 km"), ("Yörünge süresi", "yaklaşık 95 dk (550 km'de)"), ("İlk fırlatma", "2019 (ilk büyük grup)"), ("İşleten", "SpaceX"), ("Sayı", "binlerce, sürekli artıyor")],
     shot="1_live",
     body="""<h2>Starlink nedir?</h2>
<p>Starlink, SpaceX'in dünya genelinde geniş bant internet sağlamak için kurduğu uydu takımyıldızıdır. İlk büyük grup 2019'da fırlatıldı; o günden bu yana Falcon 9 roketleriyle neredeyse her hafta yeni uydular yörüngeye taşınıyor. Bugün yörüngede binlerce Starlink uydusu var ve bu sayı sürekli değiştiği için tek bir rakam vermek yanıltıcı olur. Uyduların büyük kısmı yaklaşık 540-570 km'deki kabuklarda, bir kısmı ise daha alçak yörüngelerde çalışır.</p>
<h2>Neden bu kadar alçakta uçuyorlar?</h2>
<p>Alçak yörünge, sinyalin yere gidip gelme süresini kısaltır; bu da yer eşzamanlı uydu internetine göre çok daha düşük gecikme demektir. Bedeli ise kapsama alanının küçük olmasıdır: her uydu yerden bakıldığında yalnızca birkaç dakika görünür, bu yüzden kesintisiz hizmet için binlerce uydu gerekir. Ayrıca bu irtifada atmosfer sürtünmesi, ömrü dolan uyduların birkaç yıl içinde atmosfere girip yanmasını sağlar.</p>
<h2>Starlink uyduları gökyüzünde nasıl görünür?</h2>
<p>Fırlatmadan sonraki ilk günlerde uydular henüz alçak bir park yörüngesinde, birbirine yakın dizilmiş hâlde ilerler. Bu dönemde alacakaranlıkta gökyüzünü aynı hatta geçen bir dizi ışık noktası, yani <b>Starlink treni</b> görebilirsin. Uydular kendi motorlarıyla çalışma yörüngelerine yükseldikçe dizi dağılır ve uydular çok daha sönük hâle gelir. SpaceX, parlaklığı azaltmak için uyduların tasarımında ve yönelimlerinde değişiklikler yaptı; yine de çalışma yörüngesindeki Starlink uyduları bazen karanlık bir gökyüzünde zayıf noktalar olarak fark edilir.</p>
<h3>Türkiye'den Starlink görmek için</h3>
<ul>
<li>Yeni bir fırlatmadan sonraki birkaç günü takip et; treni görme şansı en yüksek bu dönemdir.</li>
<li>Gün batımından sonraki veya gün doğumundan önceki 1-2 saati seç.</li>
<li>Şehir ışıklarından uzaklaş; çalışma yörüngesindeki uydular sönüktür.</li>
<li>Geçişin yönünü ve saatini önceden öğren; dizi birkaç dakikada gökyüzünü geçer.</li>
</ul>
<h2>Starlink'i canlı haritada izlemek</h2>
<p>Starlink'in ölçeğini anlamanın en iyi yolu, tüm takımyıldızı tek bir haritada görmektir. OrbitGrid, CelesTrak verisiyle binlerce Starlink uydusunu SGP4 modeliyle her karede yeniden hesaplayarak canlı haritada gösterir; bir uyduya dokunduğunda irtifasını, hızını, yer izini ve verinin yaşını görürsün. Uygulamanın bölge analiziyle Türkiye'nin 81 ilinden birini veya kendi çizdiğin bir alanı seçip belli bir zaman aralığında kaç farklı Starlink uydusunun geçtiğini, hücrelerin ne kadar süre dolu kaldığını ve takımyıldızı OneWeb gibi diğerleriyle karşılaştırabilirsin.</p>
<h2>Starlink ve gökbilim</h2>
<p>Bu kadar çok uydunun gökyüzünde olması, uzun pozlamalı teleskop gözlemlerinde iz bırakabildiği için gökbilimciler arasında tartışma konusu. Uydu operatörleri ve gözlemevleri bu etkiyi azaltmak için birlikte çalışıyor. Ayrıca binlerce uydunun güvenli şekilde yönetilmesi, uzay çöpü ve çarpışma riski açısından da yakından izleniyor.</p>""",
     faq=[("Gökyüzünde gördüğüm ışık dizisi Starlink mi?", "Arka arkaya aynı hatta ilerleyen, yanıp sönmeyen ışıklar büyük olasılıkla yeni fırlatılmış Starlink uydularıdır. Bu dizi fırlatmadan sonraki ilk günlerde en belirgindir."),
          ("Kaç tane Starlink uydusu var?", "Binlerce. Sayı neredeyse her hafta yapılan fırlatmalar ve emekliye ayrılan uydular nedeniyle sürekli değişir; güncel durumu CelesTrak gibi kaynaklardan izlemek en doğrusudur."),
          ("Starlink uyduları ne kadar yüksekte?", "Çoğu yaklaşık 540-570 km'de çalışır, bazı kabuklar daha alçaktadır. Yeni fırlatılan uydular önce daha alçak bir yörüngede bulunur."),
          ("Starlink'i her gece görebilir miyim?", "Genellikle hayır. Çalışma yörüngesindeki uydular sönüktür; en kolay görüldükleri zaman yeni bir fırlatmadan sonraki birkaç gündür.")],
     related=["starlink-train", "oneweb", "satellite-coverage-heatmap"]),

dict(key="hubble", kind="k1", lang="tr", path="/tr/uydular/hubble/",
     title="Hubble Uzay Teleskobu: Yörünge, Konum ve Takip",
     desc="Hubble Uzay Teleskobu nerede ve Türkiye'den görülür mü? Yaklaşık 530 km'deki yörüngesini, eğimini, tarihini ve canlı haritada nasıl takip edileceğini öğren.",
     h1="Hubble Uzay Teleskobu: yörüngesi ve takibi",
     intro="Hubble, 1990'dan beri alçak Dünya yörüngesinde çalışan NASA ve ESA ortak uzay teleskobudur. Yaklaşık 530 km civarında, 28,5° eğimli bir yörüngede kabaca 95 dakikada bir tur atar.",
     facts=[("Yörünge", "LEO, yaklaşık 530 km civarı"), ("Yörünge süresi", "yaklaşık 95 dk"), ("Eğim", "28,5°"), ("Fırlatma", "1990 (Discovery mekiği)"), ("İşletenler", "NASA, ESA")],
     shot="1_live",
     body="""<h2>Hubble nedir?</h2>
<p>Hubble Uzay Teleskobu, Nisan 1990'da Discovery uzay mekiğiyle yörüngeye yerleştirildi. Atmosferin bulanıklaştırıcı etkisinin üzerinde olduğu için galaksilerin, bulutsuların ve uzak gezegenlerin son derece keskin görüntülerini çekebiliyor. İlk yıllarında aynasındaki bir hata bulanık görüntülere yol açtı; 1993'teki ilk bakım göreviyle düzeltildi. Toplam beş mekik bakım göreviyle teleskobun cihazları yenilendi ve ömrü uzatıldı. Hubble, evrenin genişleme hızının ölçülmesinden ötegezegen atmosferlerinin incelenmesine kadar pek çok çalışmaya veri sağladı.</p>
<h2>Hubble'ın yörüngesi</h2>
<p>Hubble yaklaşık 530 km civarında, neredeyse dairesel bir yörüngede bulunur ve saniyede yaklaşık 7,6 km hızla ilerler. Yörünge eğimi 28,5°'dir; bu değer, Florida'daki Kennedy Uzay Merkezi'nin enlemine yakındır ve mekik fırlatmalarında yakıt tasarrufu sağlamıştı. Mekik programı sona erdiği için artık yeniden yükseltme yapılamıyor; ince atmosferin sürtünmesiyle irtifa yavaş yavaş azalıyor. Bu yüzden Hubble'ın yörünge verisi de zamanla güncellenmelidir.</p>
<h2>Hubble Türkiye'den görülür mü?</h2>
<p>Hubble'ın yer izi kabaca 28,5° kuzey ve güney enlemleri arasında kalır. Türkiye ise yaklaşık 36° ile 42° kuzeydedir. Bu yüzden Hubble Türkiye'den bakıldığında ya hiç ufkun üzerine çıkmaz ya da güney ufkunun çok alçağında kalır; özellikle kuzey illerinden görmek pratikte mümkün değildir. Ekvatora daha yakın ülkelerde ise Hubble alacakaranlıkta çıplak gözle görülebilen, orta parlaklıkta bir noktadır.</p>
<h3>Hubble'ı gözlemleme ipuçları</h3>
<ul>
<li>Ekvatora yakın bir yerdeysen geçişleri batıdan doğuya, görece alçak açıyla bekle.</li>
<li>ISS'ten çok daha küçük olduğu için daha sönük görünür; karanlık bir gökyüzü işe yarar.</li>
<li>Seyahatte, örneğin güney enlemlerinde bir tatilde, geçiş tahminini o konum için yeniden yap.</li>
</ul>
<h2>Hubble'ı canlı haritada takip etmek</h2>
<p>Türkiye'den gözle görmek zor olsa da Hubble'ın şu an nerede olduğunu haritada izlemek kolaydır. OrbitGrid gibi bir uydu takip uygulaması, CelesTrak yörünge elemanlarını SGP4 modeliyle işleyerek teleskobun konumunu, yer izini, irtifasını ve hızını gösterir. Yer izine baktığında, Hubble'ın neden hiçbir zaman Türkiye'nin üzerinden geçmediğini ve hep daha güneyde kaldığını açıkça görürsün.</p>
<h2>Hubble ve James Webb</h2>
<p>James Webb Uzay Teleskobu, Hubble'ın yerine geçmek için değil, onu tamamlamak için tasarlandı. Webb, Dünya yörüngesinde değil, yaklaşık 1,5 milyon km uzaktaki L2 Lagrange noktası çevresinde bulunur ve kızılötesi gözlem yapar. Bu yüzden Webb'i bir uydu haritasında Hubble gibi Dünya'nın çevresinde göremezsin. Hubble ise görünür ve morötesi ışıkta çalışmayı sürdürüyor ve hâlâ en verimli gözlemevlerinden biri.</p>""",
     faq=[("Hubble kaç kilometre yükseklikte?", "Yaklaşık 530 km civarında. Atmosfer sürtünmesi yüzünden irtifası yavaş yavaş düşüyor, bu yüzden güncel değer yörünge verisinden okunmalı."),
          ("Hubble'ı İstanbul'dan görebilir miyim?", "Pratikte hayır. 28,5° eğimli yörüngesi nedeniyle Hubble Türkiye'nin kuzeyinden bakıldığında ufkun üzerine yeterince çıkmaz."),
          ("Hubble ne zaman düşecek?", "Kesin bir tarih yok. İrtifa yavaşça azalıyor; NASA teleskobun yaşam süresini ve olası seçenekleri değerlendiriyor. Tahminler güneş etkinliğine bağlı olarak değişir."),
          ("Hubble bir turu ne kadar sürede atar?", "Yaklaşık 95 dakikada. Yani günde 15 turdan biraz fazla.")],
     related=["iss", "leo-meo-geo", "ground-track-vs-footprint"]),

dict(key="tiangong", kind="k1", lang="tr", path="/tr/uydular/tiangong/",
     title="Tiangong Uzay İstasyonu: Çin İstasyonunu Canlı Takip",
     desc="Çin'in Tiangong uzay istasyonu nerede? Yörüngesini, irtifasını ve Türkiye'den ne zaman görülebileceğini öğren; istasyonu canlı uydu haritasında takip et.",
     h1="Tiangong uzay istasyonu: nerede ve nasıl görülür?",
     intro="Tiangong, Çin'in alçak Dünya yörüngesindeki kalıcı insanlı uzay istasyonudur. Yaklaşık 380-400 km yükseklikte, 41,5° eğimli bir yörüngede döner ve Türkiye'den çıplak gözle görülebilir.",
     facts=[("Yörünge", "LEO, yaklaşık 380-400 km"), ("Yörünge süresi", "yaklaşık 92 dk"), ("Eğim", "yaklaşık 41,5°"), ("Fırlatma", "2021 (Tianhe çekirdek modülü)"), ("İşleten", "Çin İnsanlı Uzay Ajansı (CMSA)")],
     shot="1_live",
     body="""<h2>Tiangong nedir?</h2>
<p>Tiangong (Çince "gök sarayı"), Çin'in kendi uzay istasyonudur. Çekirdek modülü Tianhe 2021'de fırlatıldı; ardından Wentian ve Mengtian laboratuvar modülleri eklendi ve istasyon 2022'de T biçimli temel yapısına kavuştu. Shenzhou kapsülleriyle gelen taykonotlar istasyonda aylarca kalır; ikmal ise Tianzhou kargo araçlarıyla yapılır. Tiangong, ISS'ten daha küçüktür ama düzenli olarak mürettebat barındıran ikinci büyük istasyondur.</p>
<h2>Yörüngesi ve hızı</h2>
<p>İstasyon yaklaşık 380-400 km irtifada, saniyede yaklaşık 7,7 km hızla ilerler ve bir turu kabaca 92 dakikada tamamlar. Yörünge eğimi yaklaşık 41,5°'dir. ISS gibi Tiangong da atmosfer sürtünmesiyle yavaş yavaş alçalır ve zaman zaman motor ateşlemeleriyle yükseltilir; bu manevralardan sonra eski yörünge verisi geçiş saatlerinde sapmaya yol açabilir.</p>
<h2>Tiangong Türkiye'den görülür mü?</h2>
<p>Evet, hem de çok uygun bir konumdan. 41,5°'lik eğim, istasyonun yer izinin kabaca 41,5° kuzey enlemine kadar uzanması demektir. Türkiye'nin büyük bölümü bu sınırın biraz güneyinde kaldığı için Tiangong sık sık Türkiye'nin üzerinden ya da yakınından geçer. Karadeniz kıyısındaki iller yer izinin en kuzey ucuna denk gelir; buralarda istasyon bazen kuzey tarafında alçak bir yayla geçer. Parlaklığı ISS kadar olmasa da alacakaranlıkta çıplak gözle kolayca fark edilen, yanıp sönmeyen bir noktadır.</p>
<h3>Tiangong'u görmek için</h3>
<ol class="checks">
<li><b>Geçiş tahmini al</b> Kendi konumun için geçişin saatini, doğduğu yönü ve en yüksek açısını öğren.</li>
<li><b>Alacakaranlıkta çık</b> Gün batımından sonraki veya gün doğumundan önceki saatlerde istasyon güneş ışığını yansıtır.</li>
<li><b>ISS ile karıştırma</b> Aynı akşam iki istasyon da geçebilir; yönleri ve saatleri farklıdır, haritadan hangisi olduğunu doğrulayabilirsin.</li>
</ol>
<h2>Tiangong'u canlı haritada takip etmek</h2>
<p>Tiangong'un yer izini ISS'inkiyle karşılaştırmak, iki yörünge arasındaki farkı hemen gösterir: ISS daha kuzeye çıkar, Tiangong ise Türkiye enlemlerinin hemen üzerinde döner. OrbitGrid, CelesTrak'ın yayımladığı yörünge verisinden istasyonun konumunu SGP4 ile hesaplar; dokunduğunda irtifa, hız, yörünge elemanları ve veri yaşı görünür. Pro sürümle bir gözlem noktası için görünür geçişleri yön, yükseklik açısı ve mesafeyle tahmin edebilirsin.</p>
<h2>Neden geçiş saatleri değişiyor?</h2>
<p>Dünya her turda istasyonun altında döndüğü için yer izi her seferinde batıya kayar. Ayrıca yörünge düzlemi Dünya'nın basıklığı nedeniyle yavaşça döner (presesyon). Bu iki etki birleşince görünür geçişler birkaç günlük akşam dönemleri, ardından sabah dönemleri şeklinde gelir. Güncel veriyle yapılan bir tahmin, doğru zamanda dışarıda olmanı sağlar.</p>""",
     faq=[("Tiangong ile ISS aynı şey mi?", "Hayır. ISS beş uzay ajansının ortak istasyonudur; Tiangong ise Çin'in kendi istasyonudur. İkisi farklı yörüngelerde, farklı irtifa ve eğimlerde döner."),
          ("Tiangong'u Türkiye'den ne sıklıkla görebilirim?", "Uygun dönemlerde birkaç gün art arda görülebilir, sonra bir süre görünür geçiş olmaz. Kesin saatler için konumuna özel bir geçiş tahmini gerekir."),
          ("Tiangong ne kadar parlak?", "ISS'ten daha küçük olduğu için biraz daha sönüktür, ama iyi bir geçişte çıplak gözle kolayca görülür."),
          ("Tiangong'da şu an insan var mı?", "İstasyon genellikle sürekli mürettebatlı çalışır; görev değişimleri Shenzhou uçuşlarıyla yapılır. Güncel durum için CMSA duyurularına bakmak en doğrusudur.")],
     related=["iss", "see-satellites-tonight", "satellite-pass-prediction"]),

dict(key="gps", kind="k1", lang="tr", path="/tr/uydular/gps/",
     title="GPS Uyduları: Yörünge, Yükseklik ve Canlı Takip",
     desc="GPS uyduları nerede ve nasıl çalışır? Yaklaşık 20.200 km'deki orta yörüngeyi, 12 saatlik turu, takımyıldız yapısını ve GPS uydularını haritada izlemeyi öğren.",
     h1="GPS uyduları: orta yörüngedeki seyrüsefer takımyıldızı",
     intro="GPS, ABD'nin küresel konum belirleme sistemidir ve uyduları alçak değil, orta Dünya yörüngesinde, yaklaşık 20.200 km yükseklikte döner. Her uydu bir turu yaklaşık 12 saatte tamamlar.",
     facts=[("Yörünge", "MEO, yaklaşık 20.200 km"), ("Yörünge süresi", "yaklaşık 12 sa"), ("Eğim", "yaklaşık 55°"), ("İlk fırlatma", "1978"), ("İşleten", "ABD Uzay Kuvvetleri")],
     shot="1_live",
     body="""<h2>GPS nasıl çalışır?</h2>
<p>Her GPS uydusu, çok hassas atom saatlerine dayanan zaman bilgisini ve kendi yörünge verisini sürekli yayınlar. Telefonundaki alıcı en az dört uydunun sinyalini alır, sinyallerin ne kadar sürede geldiğini karşılaştırır ve buradan enlem, boylam, yükseklik ve saati hesaplar. Sistemin temelinde en az 24 uyduluk bir takımyıldız bulunur; yedeklerle birlikte genellikle daha fazla uydu aktiftir. Böylece dünyanın neredeyse her yerinden aynı anda birden çok GPS uydusu görülür.</p>
<h2>Neden orta yörünge?</h2>
<p>GPS uyduları alçak Dünya yörüngesinde (LEO) değil, orta Dünya yörüngesindedir (MEO). Yaklaşık 20.200 km irtifada her uydu yerden bakıldığında Dünya'nın çok geniş bir kısmını görür; bu da küresel kapsama için birkaç düzine uydunun yeterli olmasını sağlar. Uydular altı yörünge düzlemine dağılmıştır ve her düzlem yaklaşık 55° eğimlidir. Bir tur yaklaşık 12 saat sürer, yani bir uydu günde yaklaşık iki kez Dünya'yı dolaşır ve yer izi neredeyse her gün tekrar eder.</p>
<div class="table-scroll"><table>
<tr><th>Özellik</th><th>GPS (MEO)</th><th>ISS (LEO)</th></tr>
<tr><td>İrtifa</td><td>yaklaşık 20.200 km</td><td>yaklaşık 420 km</td></tr>
<tr><td>Bir tur</td><td>yaklaşık 12 saat</td><td>yaklaşık 92 dakika</td></tr>
<tr><td>Hız</td><td>yaklaşık 3,9 km/sn</td><td>yaklaşık 7,7 km/sn</td></tr>
<tr><td>Çıplak gözle görünür mü?</td><td>Hayır</td><td>Evet</td></tr>
</table></div>
<h2>GPS uydularını görebilir miyim?</h2>
<p>Hayır. GPS uyduları o kadar uzaktadır ki çıplak gözle görülmezler. Onları "görmenin" yolu ya telefonundaki bir GNSS durum ekranı ya da bir uydu takip haritasıdır. Haritada GPS uydularının ISS veya Starlink gibi hızla kaymadığını, çok daha geniş ve yavaş yer izleri çizdiğini fark edersin.</p>
<h3>Diğer küresel seyrüsefer sistemleri</h3>
<ul>
<li><b>GLONASS:</b> Rusya'nın sistemi, yine orta yörüngede.</li>
<li><b>Galileo:</b> Avrupa Birliği'nin sistemi, yaklaşık 23.200 km'de.</li>
<li><b>BeiDou:</b> Çin'in sistemi; orta yörünge uydularının yanında yer eşzamanlı ve eğik yer eşzamanlı uydular da içerir.</li>
</ul>
<p>Bugünkü telefonların çoğu bu sistemlerin birkaçını birlikte kullanır; buna genel olarak GNSS denir.</p>
<h2>GPS uydularını haritada takip etmek</h2>
<p>OrbitGrid'in canlı haritası, alçak yörüngedeki uyduların yanında GPS uydularını da gösterir. Konumlar CelesTrak verisinden SGP4 modeliyle hesaplanır; bir uyduya dokunduğunda irtifasını, hızını, yörünge elemanlarını ve verinin yaşını görebilirsin. Bölge analizinde GPS'i Starlink veya Iridium gibi alçak yörünge takımyıldızlarıyla karşılaştırmak, iki yörünge türü arasındaki farkı somut olarak gösterir: GPS uyduları bir hücrede saatlerce kalırken alçak yörünge uyduları birkaç dakikada geçer.</p>
<p>Not: GPS'in konum doğruluğu, uyduların kendi yayınladığı hassas yörünge verisine dayanır. Takip uygulamalarında kullanılan herkese açık TLE verisi görselleştirme ve geçiş analizi için yeterlidir, ama seyrüsefer hassasiyeti için tasarlanmamıştır.</p>""",
     faq=[("GPS uyduları kaç kilometre yüksekte?", "Yaklaşık 20.200 km. Bu, ISS'in yaklaşık 50 katı uzaklıktır ve orta Dünya yörüngesi (MEO) olarak adlandırılır."),
          ("Kaç GPS uydusu var?", "Sistem en az 24 uydu için tasarlandı; yedeklerle birlikte genellikle 30 civarında uydu aktiftir. Güncel sayı ABD Uzay Kuvvetleri ve CelesTrak'tan izlenebilir."),
          ("GPS uydularını gece görebilir miyim?", "Hayır, çok uzakta ve sönük oldukları için çıplak gözle görülmezler. Ancak bir takip haritasında konumlarını izleyebilirsin."),
          ("GPS internet olmadan çalışır mı?", "Evet. GPS alıcısı uydulardan gelen sinyali doğrudan alır; internet yalnızca harita indirmek veya ilk konumu hızlandırmak için kullanılır.")],
     related=["leo-meo-geo", "iridium", "tle-and-sgp4"]),

dict(key="iridium", kind="k1", lang="tr", path="/tr/uydular/iridium/",
     title="Iridium Uyduları: Kutupsal Takımyıldız ve Canlı Takip",
     desc="Iridium uyduları nedir, Iridium parlaması neden bitti? Yaklaşık 780 km'deki kutupsal yörüngeyi, 66 aktif uyduyu ve Iridium NEXT'i haritada izlemeyi öğren.",
     h1="Iridium uyduları: kutuptan kutuba uydu telefonu ağı",
     intro="Iridium, yaklaşık 780 km yükseklikte, kutuplara yakın yörüngelerde dönen uydu telefonu ve veri takımyıldızıdır. 66 aktif uydu, Dünya'nın her noktasını, kutuplar dâhil, kapsayacak şekilde dizilmiştir.",
     facts=[("Yörünge", "LEO, yaklaşık 780 km"), ("Yörünge süresi", "yaklaşık 100 dk"), ("Eğim", "yaklaşık 86,4°"), ("Aktif uydu", "66 (yedekler hariç)"), ("Nesil", "Iridium NEXT, 2017-2019")],
     shot="1_live",
     body="""<h2>Iridium nedir?</h2>
<p>Iridium, uydu telefonları, mesajlaşma cihazları, gemi ve uçak terminalleri için küresel iletişim sağlayan bir takımyıldızdır. İlk nesil uydular 1997-2002 arasında fırlatıldı. 2017-2019 arasında SpaceX Falcon 9 roketleriyle fırlatılan Iridium NEXT uyduları eski nesli tamamen yerinden etti. Sistemin özelliği, uyduların birbirleriyle doğrudan bağlantı kurmasıdır: bir çağrı yerdeki istasyona inmeden önce uydudan uyduya aktarılabilir. Bu sayede okyanusun ortasında ya da kutuplarda bile hizmet verilebilir.</p>
<h2>Yörünge yapısı</h2>
<p>Iridium uyduları yaklaşık 780 km irtifada, yaklaşık 86,4° eğimli, kutuplara yakın altı yörünge düzlemine dağılmıştır. Her düzlemde 11 aktif uydu bulunur ve toplam 66 aktif uyduya yörüngedeki yedekler eklenir. Bir tur yaklaşık 100 dakika sürer. Düzlemler kutuplarda birleştiği için yüksek enlemlerde uydular sık sık yan yana gelir; ekvator ve Türkiye gibi orta enlemlerde ise aralar biraz daha açıktır ama kapsama kesintisizdir.</p>
<h2>Iridium parlamaları neden bitti?</h2>
<p>İlk nesil Iridium uydularının ayna gibi parlayan, düz antenleri vardı. Güneş ışığı bu antenlerden belirli bir açıyla yansıdığında yerdeki gözlemci birkaç saniye boyunca gökyüzünde aniden parlayıp sönen çok parlak bir ışık görürdü. Bunlara <b>Iridium parlaması</b> (Iridium flare) denirdi ve önceden tahmin edilebildikleri için amatör gökbilimcilerin favorisiydi. Iridium NEXT uydularının tasarımı farklı olduğu için bu belirgin parlamalar oluşmuyor; eski uyduların büyük kısmı da 2019'a kadar yörüngeden indirildi. Bugün Iridium uyduları çıplak gözle sönük, sıradan uydu noktaları gibi görünür.</p>
<h3>Iridium'u gözlemlemek</h3>
<ul>
<li>Alacakaranlıkta, karanlık bir yerden, kuzey-güney yönünde ilerleyen sönük noktalara bak.</li>
<li>Kutupsal yörüngeleri nedeniyle Iridium uyduları çoğunlukla kuzeyden güneye veya güneyden kuzeye geçer.</li>
<li>Hangi noktanın Iridium olduğunu anlamak için bir canlı haritayla karşılaştır.</li>
</ul>
<h2>Iridium'u canlı haritada takip etmek</h2>
<p>Haritada Iridium takımyıldızına bakmak, kutupsal bir takımyıldızın nasıl kurulduğunu güzelce gösterir: uydular, birbirine paralel ve kutuplarda kesişen çizgiler boyunca düzenli aralıklarla ilerler. OrbitGrid, Iridium uydularını CelesTrak verisiyle SGP4 üzerinden hesaplayarak canlı gösterir. Bölge analizinde Iridium'u Starlink veya OneWeb ile karşılaştırarak, örneğin Türkiye üzerinde belirli bir sürede kaç benzersiz uydunun geçtiğini ve kapsama boşluklarının nerede oluştuğunu görebilirsin. Bu karşılaştırmalar OrbitGrid Pro'nun analiz özellikleri arasında.</p>
<h2>Iridium ve diğer takımyıldızlar</h2>
<p>Iridium, binlerce uyduya sahip yeni nesil internet takımyıldızlarına göre çok daha küçük bir ağdır; çünkü amacı yüksek bant genişliği değil, düşük veri hızında ama her yerde çalışan güvenilir bağlantıdır. Aynı zamanda alçak yörüngedeki ilk büyük ticari takımyıldızlardan biri olarak, sonraki sistemlerin tasarımına da örnek oldu.</p>""",
     faq=[("Iridium parlamasını hâlâ görebilir miyim?", "Pratikte hayır. Parlamalara neden olan ilk nesil uydular emekliye ayrıldı; Iridium NEXT uyduları aynı türde parlak yansımalar üretmez."),
          ("Kaç Iridium uydusu var?", "Sistem 66 aktif uydu ile çalışır; bunlara yörüngedeki birkaç yedek uydu eklenir."),
          ("Iridium uyduları ne kadar yüksekte?", "Yaklaşık 780 km'de, kutuplara yakın yörüngelerde döner ve bir turu yaklaşık 100 dakikada tamamlar."),
          ("Iridium Türkiye'de kapsama veriyor mu?", "Takımyıldız tüm Dünya'yı kapsayacak şekilde tasarlanmıştır. Cihaz kullanımına dair yerel kurallar ise ülkeden ülkeye değişebilir.")],
     related=["oneweb", "starlink", "satellite-coverage-heatmap"]),

dict(key="oneweb", kind="k1", lang="tr", path="/tr/uydular/oneweb/",
     title="OneWeb Uyduları: Yörünge, Kapsama ve Canlı Takip",
     desc="OneWeb uyduları nedir ve Starlink'ten farkı ne? Yaklaşık 1.200 km'deki kutupsal yörüngeyi, Eutelsat OneWeb takımyıldızını ve canlı harita takibini öğren.",
     h1="OneWeb uyduları: 1.200 km'deki internet takımyıldızı",
     intro="OneWeb, yaklaşık 1.200 km yükseklikte, kutuplara yakın yörüngelerde dönen yüzlerce uydudan oluşan bir uydu internet takımyıldızıdır. Bugün Eutelsat grubunun bir parçası olarak Eutelsat OneWeb adıyla işletiliyor.",
     facts=[("Yörünge", "LEO, yaklaşık 1.200 km"), ("Yörünge süresi", "yaklaşık 109 dk"), ("Eğim", "yaklaşık 87,9°"), ("İlk fırlatma", "2019"), ("İşleten", "Eutelsat OneWeb")],
     shot="2_heatmap",
     body="""<h2>OneWeb nedir?</h2>
<p>OneWeb, özellikle işletmelere, hükümetlere, denizcilik ve havacılığa geniş bant bağlantı sağlamayı hedefleyen bir alçak yörünge takımyıldızıdır. İlk uydular 2019'da fırlatıldı; birinci nesil takımyıldız 2023'te tamamlandı. Şirket 2023'te Eutelsat ile birleşti. OneWeb, hizmeti doğrudan bireysel kullanıcılara satmak yerine genellikle yerel telekom şirketleri ve servis sağlayıcılar üzerinden sunar.</p>
<h2>Yörünge yapısı</h2>
<p>OneWeb uyduları yaklaşık 1.200 km irtifada, yaklaşık 87,9° eğimli, kutuplara yakın düzlemlerde döner. Bu irtifa Starlink'in çalışma yörüngesinin kabaca iki katıdır. Daha yüksekte olmanın iki sonucu vardır: her uydu daha geniş bir alanı görür, bu yüzden küresel kapsama için daha az uydu gerekir; ancak sinyalin gidip gelme süresi biraz uzar. Ayrıca bu irtifada atmosfer sürtünmesi çok zayıftır, bu nedenle emekliye ayrılan uyduların kontrollü şekilde yörüngeden indirilmesi önem taşır.</p>
<div class="table-scroll"><table>
<tr><th>Özellik</th><th>OneWeb</th><th>Starlink</th></tr>
<tr><td>Tipik irtifa</td><td>yaklaşık 1.200 km</td><td>yaklaşık 540-570 km</td></tr>
<tr><td>Bir tur</td><td>yaklaşık 109 dakika</td><td>yaklaşık 95 dakika</td></tr>
<tr><td>Uydu sayısı</td><td>yüzlerce</td><td>binlerce</td></tr>
<tr><td>Yörünge düzlemleri</td><td>kutupsala yakın</td><td>çoğunlukla eğik, bir kısmı kutupsal</td></tr>
</table></div>
<h2>OneWeb uyduları gökyüzünde görülür mü?</h2>
<p>OneWeb uyduları daha yüksekte olduğu ve sayıca daha az olduğu için Starlink kadar dikkat çekmez. Karanlık bir gökyüzünde, alacakaranlıktan sonra sönük noktalar olarak görülebilirler; yüksek irtifaları sayesinde gece yarısına yakın saatlerde de güneş ışığı almaya devam edebilirler, özellikle yaz aylarında. Çıplak gözle görmek için ışık kirliliğinden uzak bir yer ve biraz sabır gerekir; dürbün işini kolaylaştırır.</p>
<h2>OneWeb'i canlı haritada takip etmek</h2>
<p>OneWeb'in kutupsal düzenini haritada görmek, onu Starlink'in eğik kabuklarından ayırmanın en kolay yoludur. OrbitGrid, CelesTrak verisiyle OneWeb uydularını SGP4 üzerinden hesaplayarak canlı haritada gösterir. Uygulamanın takımyıldız karşılaştırması ve bölge analiziyle Türkiye'yi veya bir ili seçip, aynı zaman aralığında OneWeb ve Starlink'in kaç geçiş yaptığını, kaç benzersiz uydunun geldiğini ve hücrelerin ne kadar süre dolu kaldığını yan yana görebilirsin. Isı haritası, kutupsal bir takımyıldızın enleme göre nasıl yoğunlaştığını da gösterir.</p>
<h3>Analizde dikkat edilecekler</h3>
<ul>
<li>Uydu sayıları zamanla değiştiği için karşılaştırmaları güncel veriyle yap.</li>
<li>Kutupsal takımyıldızlarda yüksek enlemlerde geçiş yoğunluğu artar; Türkiye gibi orta enlemlerde daha dengelidir.</li>
<li>Bir uydunun bir hücreden geçmesi, o hücrede hizmet verildiği anlamına gelmez; bu yalnızca geometrik bir geçiştir.</li>
</ul>""",
     faq=[("OneWeb ile Starlink arasındaki fark ne?", "OneWeb yaklaşık 1.200 km'de, daha az sayıda uyduyla çalışır ve genellikle servis sağlayıcılar üzerinden satılır. Starlink daha alçakta, binlerce uyduyla doğrudan kullanıcıya hizmet verir."),
          ("OneWeb kaç uydudan oluşuyor?", "Yüzlerce. Birinci nesil takımyıldız tamamlandı, yeni nesil uydular da planlanıyor; güncel sayı için CelesTrak'a bakmak en doğrusu."),
          ("OneWeb uydularını çıplak gözle görebilir miyim?", "Karanlık bir gökyüzünde sönük noktalar olarak görülebilirler ama Starlink treni gibi belirgin değildirler."),
          ("OneWeb uyduları neden kutupsal yörüngede?", "Kutupsala yakın düzlemler, takımyıldızın kutuplar dâhil tüm Dünya'yı kapsamasını sağlar.")],
     related=["starlink", "iridium", "satellite-coverage-heatmap"]),

dict(key="noaa-weather", kind="k1", lang="tr", path="/tr/uydular/noaa-hava-durumu-uydulari/",
     title="NOAA Hava Durumu Uyduları: JPSS, NOAA-20 ve NOAA-21",
     desc="NOAA kutupsal hava durumu uyduları nedir? JPSS, NOAA-20 ve NOAA-21'in yaklaşık 824 km'deki güneş eşzamanlı yörüngesini ve uyduları canlı takip etmeyi öğren.",
     h1="NOAA kutupsal hava durumu uyduları",
     intro="NOAA'nın kutupsal yörüngeli hava durumu uyduları, Dünya'yı günde iki kez baştan sona tarayarak hava tahmin modellerine veri sağlar. Bugünkü nesil JPSS programına ait Suomi NPP, NOAA-20 ve NOAA-21 uydularıdır.",
     facts=[("Yörünge", "Güneş eşzamanlı LEO, yaklaşık 824 km"), ("Yörünge süresi", "yaklaşık 101 dk"), ("Eğim", "yaklaşık 98,7°"), ("Uydular", "Suomi NPP (2011), NOAA-20 (2017), NOAA-21 (2022)"), ("İşletenler", "NOAA, NASA")],
     shot="1_live",
     body="""<h2>Kutupsal hava durumu uyduları ne yapar?</h2>
<p>Hava durumu uyduları iki ana gruba ayrılır. Yer eşzamanlı uydular yaklaşık 36.000 km'den aynı bölgeyi sürekli izler ve bulutların hareketini gösteren animasyonlar üretir. Kutupsal yörüngeli uydular ise çok daha alçakta, kuzeyden güneye dönerek tüm Dünya'yı tarar ve sıcaklık, nem, bulut, deniz yüzeyi, kar ve buz gibi ayrıntılı ölçümler alır. Sayısal hava tahmin modellerinin kullandığı en değerli verilerin önemli bir kısmı bu kutupsal uydulardan gelir.</p>
<h2>JPSS: bugünkü nesil</h2>
<p>ABD'nin Ortak Kutupsal Uydu Sistemi (JPSS), NOAA ve NASA'nın ortak programıdır. 2011'de fırlatılan Suomi NPP öncü uydu olarak görev yaptı; ardından 2017'de NOAA-20 (JPSS-1) ve 2022'de NOAA-21 (JPSS-2) geldi. Bu uydular VIIRS görüntüleyicisi, ATMS mikrodalga ve CrIS kızılötesi sesleyicileri gibi cihazlar taşır. VIIRS ile çekilen gece görüntüleri, şehir ışıklarını ve orman yangınlarını da gösterir. Önceki POES nesline ait NOAA-15, NOAA-18 ve NOAA-19 uyduları uzun yıllar 137 MHz bandındaki APT yayınlarıyla amatör alıcıların ilgisini çekti; bu eski uydular büyük ölçüde hizmetten çıkarıldı.</p>
<h2>Güneş eşzamanlı yörünge nedir?</h2>
<p>JPSS uyduları yaklaşık 824 km'de, yaklaşık 98,7° eğimli güneş eşzamanlı bir yörüngededir. Bu eğimde Dünya'nın basıklığı, yörünge düzlemini yılda bir tam tur döndürür; böylece uydu her gün aynı yerin üzerinden yaklaşık aynı yerel saatte geçer. JPSS uyduları ekvatoru öğleden sonra yaklaşık 13.30 civarında geçer. Sabit ışık koşulları, farklı günlerin görüntülerini karşılaştırmayı kolaylaştırır. Avrupa'nın sabah yörüngesindeki MetOp uydularıyla birlikte, Dünya düzenli aralıklarla taranmış olur.</p>
<h3>Türkiye üzerinden geçişler</h3>
<ul>
<li>Her JPSS uydusu Türkiye'nin üzerinden günde kabaca iki kez geçer: biri gündüz, biri gece.</li>
<li>Geçişler kuzey-güney yönündedir ve ardışık turlarda yer izi batıya kayar.</li>
<li>Uydular çıplak gözle sönüktür; alacakaranlıkta karanlık bir gökyüzünde zayıf bir nokta olarak görülebilirler.</li>
</ul>
<h2>Hava durumu uydularını canlı takip etmek</h2>
<p>Kutupsal bir uydunun yer izini haritada görmek, "günde iki geçiş" mantığını hemen anlaşılır kılar. OrbitGrid'in canlı haritası hava durumu ve yer gözlem uydularını CelesTrak verisiyle SGP4 üzerinden hesaplayarak gösterir; bir uyduya dokunduğunda irtifa, hız, yörünge elemanları ve veri yaşı görünür. Bölge analiziyle Türkiye'nin bir ilini seçip bir hafta içinde NOAA-20 ve NOAA-21'in kaç kez geçtiğini ve geçişler arasındaki en uzun boşluğu çıkarabilirsin.</p>
<p>Hava durumu uydularının verisi, meteoroloji kurumları tarafından tahmin modellerine aktarılır. Türkiye'de de Meteoroloji Genel Müdürlüğü gibi kurumlar uluslararası uydu verilerinden yararlanır. Kendi alıcınla veri almak istiyorsan, hangi uydunun hangi frekansta ve hangi formatta yayın yaptığını güncel kaynaklardan kontrol etmelisin; uydu nesilleri değiştikçe bu bilgiler de değişir.</p>""",
     faq=[("NOAA-20 ve NOAA-21 ne kadar yüksekte?", "Her ikisi de yaklaşık 824 km'de, güneş eşzamanlı kutupsal bir yörüngede döner ve bir turu yaklaşık 101 dakikada tamamlar."),
          ("Güneş eşzamanlı yörüngenin avantajı ne?", "Uydu her gün aynı bölgenin üzerinden aynı yerel saatte geçer. Böylece ışık koşulları sabit kalır ve görüntüler karşılaştırılabilir olur."),
          ("Hava durumu uyduları Türkiye'yi ne sıklıkla görür?", "Bir JPSS uydusu Türkiye'nin üzerinden günde kabaca iki kez geçer. Yer eşzamanlı uydular ise bölgeyi sürekli izler."),
          ("NOAA uydularından kendim görüntü alabilir miyim?", "Eski POES uyduları APT yayınıyla bunu mümkün kılıyordu, ancak bu uydular büyük ölçüde emekliye ayrıldı. Güncel uyduların yayın biçimleri daha gelişmiş alıcı gerektirir.")],
     related=["sentinel", "landsat", "leo-meo-geo"]),

dict(key="sentinel", kind="k1", lang="tr", path="/tr/uydular/sentinel/",
     title="Sentinel Uyduları: Copernicus Yer Gözlem Ailesi",
     desc="Copernicus Sentinel uyduları nedir? Sentinel-1 radar, Sentinel-2 optik ve diğer görevlerin yörüngesini, ücretsiz verisini ve uyduları canlı takip etmeyi öğren.",
     h1="Sentinel uyduları: Avrupa'nın Copernicus yer gözlem ailesi",
     intro="Sentinel uyduları, Avrupa Birliği'nin Copernicus programı için ESA'nın geliştirdiği yer gözlem uydularıdır. Çoğu yaklaşık 700-830 km'deki güneş eşzamanlı yörüngelerde döner ve verileri herkese ücretsiz açıktır.",
     facts=[("Program", "Copernicus (AB ve ESA)"), ("Yörünge", "Çoğu güneş eşzamanlı LEO, yaklaşık 700-830 km"), ("İlk fırlatma", "2014 (Sentinel-1A)"), ("Sentinel-2 yörüngesi", "yaklaşık 786 km"), ("Veri", "ücretsiz ve açık")],
     shot="1_live",
     body="""<h2>Copernicus ve Sentinel nedir?</h2>
<p>Copernicus, Avrupa Birliği'nin yer gözlem programıdır; uzay bileşeni ESA tarafından geliştirilir, bazı uydular EUMETSAT tarafından işletilir. Programın merkezinde, her biri farklı bir görev için tasarlanmış Sentinel uyduları vardır. Sentinel verileri herkese ücretsiz ve açık olarak sunulur; tarım, ormancılık, afet yönetimi, şehircilik, iklim ve deniz araştırmalarında yaygın olarak kullanılır. 6 Şubat 2023 Kahramanmaraş merkezli depremlerden sonra Copernicus Acil Durum Yönetim Servisi de devreye girerek hasar haritaları üretti.</p>
<h2>Sentinel ailesinin başlıca üyeleri</h2>
<div class="table-scroll"><table>
<tr><th>Görev</th><th>Ne ölçer?</th><th>Yörünge</th></tr>
<tr><td>Sentinel-1</td><td>C bandı radar; bulut ve gece fark etmeksizin yüzey görüntüsü</td><td>güneş eşzamanlı, yaklaşık 693 km</td></tr>
<tr><td>Sentinel-2</td><td>13 bantlı optik görüntüleme, 10 m'ye kadar çözünürlük</td><td>güneş eşzamanlı, yaklaşık 786 km</td></tr>
<tr><td>Sentinel-3</td><td>deniz ve kara yüzeyi sıcaklığı, renk, yükseklik</td><td>güneş eşzamanlı, yaklaşık 814 km</td></tr>
<tr><td>Sentinel-5P</td><td>atmosferdeki gazlar ve hava kirliliği</td><td>güneş eşzamanlı, yaklaşık 824 km</td></tr>
<tr><td>Sentinel-6</td><td>deniz seviyesi yükseklik ölçümü</td><td>eğik yörünge, yaklaşık 1.336 km</td></tr>
</table></div>
<p>Her görev genellikle iki uyduyla çalışır; ikinci uydu tekrar ziyaret sıklığını iki katına çıkarır. Örneğin Sentinel-2 uydularının birlikte aynı bölgeyi ekvatorda yaklaşık beş günde bir görüntülemesi hedeflenir.</p>
<h2>Radar mı optik mi?</h2>
<p>Sentinel-2 gibi optik uydular güneş ışığına ihtiyaç duyar ve bulutların arkasını göremez. Sentinel-1'in radarı ise kendi sinyalini gönderip yansımasını ölçtüğü için gece ve bulutlu havada da çalışır. Radar verisi, deprem sonrası yer değiştirmelerini ölçmek, sel alanlarını belirlemek ve deniz buzunu izlemek için özellikle değerlidir. İki veri türünün birlikte kullanılması, Türkiye'deki tarım alanlarından baraj göllerine kadar pek çok konuda güçlü bir izleme imkânı sunar.</p>
<h2>Sentinel uydularını takip etmek</h2>
<p>Bir Sentinel uydusunun ne zaman bölgenin üzerinden geçeceğini bilmek, yeni bir görüntünün ne zaman gelebileceğini tahmin etmeye yardımcı olur. OrbitGrid'in canlı haritası yer gözlem uydularını CelesTrak verisiyle SGP4 modeli üzerinden hesaplar; bir uyduya dokunduğunda yer izini, irtifasını ve yörünge elemanlarını görürsün. Bölge analiziyle bir ili ya da kendi çizdiğin bir alanı seçip, belirli bir dönemde Sentinel uydularının kaç kez geçtiğini ve geçişler arasındaki en uzun boşluğu çıkarabilirsin.</p>
<h3>Bilmen gerekenler</h3>
<ul>
<li>Bir uydunun bölgenin üzerinden geçmesi, o anda görüntü alındığı anlamına gelmez; görüntüleme planları görevin işletme kurallarına bağlıdır.</li>
<li>Sentinel'lerin görüntüleme şeridi (swath) yer izinin iki yanında belirli bir genişliğe yayılır.</li>
<li>Görüntülere Copernicus'un resmi veri portalları üzerinden ulaşabilirsin.</li>
</ul>""",
     faq=[("Sentinel uydu görüntüleri ücretsiz mi?", "Evet. Copernicus programının veri politikası gereği Sentinel verileri herkese ücretsiz ve açık olarak sunulur."),
          ("Sentinel-2 ne kadar ayrıntı gösterir?", "Bazı bantlarda 10 metreye kadar çözünürlük sunar. Bu, tarlaları, yolları ve büyük binaları ayırt etmek için yeterlidir, ama tek tek araçları göstermez."),
          ("Sentinel-1 neden bulutların arkasını görebiliyor?", "Çünkü radar kendi mikrodalga sinyalini gönderir ve yansımasını ölçer. Bu sinyal bulutlardan geçer ve güneş ışığına ihtiyaç duymaz."),
          ("Sentinel uyduları ne kadar yüksekte?", "Çoğu yaklaşık 700-830 km'de, güneş eşzamanlı yörüngededir. Sentinel-6 ise yaklaşık 1.336 km'de, farklı bir yörüngede döner.")],
     related=["landsat", "noaa-weather", "turksat-gokturk"]),

dict(key="landsat", kind="k1", lang="tr", path="/tr/uydular/landsat/",
     title="Landsat Uyduları: Landsat 8 ve 9 Yörünge ve Takip",
     desc="Landsat uyduları nedir? 1972'den bu yana süren programı, Landsat 8 ve 9'un yaklaşık 705 km'deki güneş eşzamanlı yörüngesini ve uyduları canlı takip etmeyi öğren.",
     h1="Landsat: 50 yılı aşan yer gözlem programı",
     intro="Landsat, 1972'den bu yana Dünya'nın kara yüzeyini kesintisiz görüntüleyen NASA ve USGS ortak programıdır. Bugün Landsat 8 ve Landsat 9, yaklaşık 705 km'deki güneş eşzamanlı yörüngede birlikte çalışıyor.",
     facts=[("Yörünge", "Güneş eşzamanlı LEO, yaklaşık 705 km"), ("Yörünge süresi", "yaklaşık 99 dk"), ("Eğim", "yaklaşık 98,2°"), ("Tekrar ziyaret", "uydu başına 16 gün, ikisi birlikte 8 gün"), ("İşletenler", "NASA, USGS")],
     shot="1_live",
     body="""<h2>Landsat neden önemli?</h2>
<p>İlk Landsat uydusu 1972'de fırlatıldı. O günden bu yana program, kara yüzeyinin uzaydan çekilmiş en uzun kesintisiz kaydını oluşturdu. Bu arşiv sayesinde ormanların azalması, şehirlerin büyümesi, göllerin küçülmesi ve tarım alanlarının değişimi onlarca yıl geriye doğru izlenebiliyor. Türkiye'de de Tuz Gölü'nün mevsimsel değişimi, büyük barajların dolması ya da kıyı şeridindeki yapılaşma gibi konular Landsat görüntüleriyle yıllar boyunca karşılaştırılabilir. Arşivin 2008'de ücretsiz erişime açılması, kullanımı büyük ölçüde artırdı.</p>
<h2>Landsat 8 ve Landsat 9</h2>
<p>Landsat 8 2013'te, Landsat 9 2021'de fırlatıldı. İki uydu da OLI optik görüntüleyicisi ve TIRS termal kızılötesi algılayıcısının benzerlerini taşır. Optik bantlarda çözünürlük 30 metre, pankromatik bantta 15 metredir; termal bantlar yüzey sıcaklığını ölçer. Her uydu aynı bölgeyi 16 günde bir görüntüler; iki uydu birbirine göre kaydırılmış konumda olduğu için birlikte 8 günde bir tekrar ziyaret sağlanır.</p>
<h2>Yörünge</h2>
<p>Landsat uyduları yaklaşık 705 km irtifada, yaklaşık 98,2° eğimli güneş eşzamanlı yörüngededir ve bir turu yaklaşık 99 dakikada tamamlar. Ekvatoru sabah saatlerinde, yerel saatle yaklaşık 10.00 civarında geçerler. Sabah geçişi, öğleden sonra sık oluşan konvektif bulutlardan kaçınmaya yardımcı olur ve gölgeler araziyi belirginleştirir. Uydular Dünya Referans Sistemi (WRS-2) adlı sabit bir yol ve sıra ızgarasını izler; böylece her sahne yıllar içinde aynı çerçeveden çekilir.</p>
<div class="table-scroll"><table>
<tr><th>Özellik</th><th>Landsat 8/9</th><th>Sentinel-2</th></tr>
<tr><td>İrtifa</td><td>yaklaşık 705 km</td><td>yaklaşık 786 km</td></tr>
<tr><td>En iyi optik çözünürlük</td><td>15 m (pankromatik)</td><td>10 m</td></tr>
<tr><td>Termal bant</td><td>var</td><td>yok</td></tr>
<tr><td>Arşiv başlangıcı</td><td>1972</td><td>2015</td></tr>
</table></div>
<p>Landsat ve Sentinel-2 verileri birbirini tamamlar; birlikte kullanıldıklarında aynı bölge için çok daha sık temiz görüntü elde edilebilir.</p>
<h2>Landsat'ı canlı takip etmek</h2>
<p>Landsat'ın yer izini haritada izlemek, uydunun Türkiye'yi kuzeyden güneye şeritler hâlinde nasıl taradığını gösterir. OrbitGrid, CelesTrak verisiyle Landsat 8 ve 9'un konumunu SGP4 üzerinden hesaplayarak canlı haritada gösterir; dokunduğunda irtifa, hız, yörünge elemanları ve veri yaşı görünür. Pro sürümdeki bölge analiziyle bir ilin üzerinden belirli bir dönemde kaç geçiş olduğunu çıkarabilir, sonuçları CSV veya GeoJSON olarak dışa aktarabilirsin.</p>
<h3>Görüntülere nasıl ulaşılır?</h3>
<ul>
<li>Landsat görüntüleri USGS'nin resmi arşivlerinden ücretsiz indirilebilir.</li>
<li>Bulut oranına göre filtreleme yapmak, kullanılabilir sahneleri bulmayı hızlandırır.</li>
<li>Yıllar arası karşılaştırma yaparken aynı mevsimden sahneler seçmek daha anlamlı sonuç verir.</li>
</ul>""",
     faq=[("Landsat görüntüleri ücretsiz mi?", "Evet. 2008'den bu yana Landsat arşivi herkese ücretsiz olarak açıktır."),
          ("Landsat aynı yeri ne sıklıkla görüntüler?", "Her uydu 16 günde bir. Landsat 8 ve 9 birlikte çalıştığı için aynı bölge yaklaşık 8 günde bir görüntülenir."),
          ("Landsat ne kadar ayrıntı gösterir?", "Optik bantlarda 30 m, pankromatik bantta 15 m çözünürlük sunar. Tarlaları ve büyük yapıları ayırt eder, ama tek tek araçları göstermez."),
          ("Landsat ile Sentinel-2 arasındaki fark ne?", "Sentinel-2 daha yüksek çözünürlük ve daha sık tekrar sunar; Landsat ise termal bant ve 1972'ye uzanan arşiviyle öne çıkar.")],
     related=["sentinel", "noaa-weather", "ground-track-vs-footprint"]),

dict(key="turksat-gokturk", kind="k1", lang="tr", path="/tr/uydular/turksat-gokturk-imece/",
     title="Türksat, Göktürk ve İMECE: Türk Uyduları Rehberi",
     desc="Türk uyduları hangi yörüngede? Yer eşzamanlı Türksat haberleşme uydularını, alçak yörüngedeki Göktürk ve İMECE yer gözlem uydularını ve nasıl takip edildiğini öğren.",
     h1="Türk uyduları: Türksat, Göktürk ve İMECE",
     intro="Türkiye'nin uyduları iki ana gruba ayrılır: yaklaşık 35.786 km'deki yer eşzamanlı yörüngede çalışan Türksat haberleşme uyduları ve alçak, güneş eşzamanlı yörüngelerde dönen Göktürk ve İMECE gibi yer gözlem uyduları. İki grubun yörüngeleri ve takip yöntemleri birbirinden çok farklıdır.",
     facts=[("Türksat", "Haberleşme, yer eşzamanlı yörünge (GEO)"), ("Göktürk-1 ve 2", "Yer gözlem, güneş eşzamanlı LEO"), ("İMECE", "Yer gözlem, güneş eşzamanlı LEO, 2023"), ("Türksat 6A", "Yerli haberleşme uydusu, 2024"), ("Kurumlar", "Türksat AŞ, TÜBİTAK UZAY, TUSAŞ")],
     shot="3_cities",
     body="""<h2>Türksat haberleşme uyduları</h2>
<p>Türksat uyduları, televizyon yayını, veri ve haberleşme hizmetleri sunan haberleşme uydularıdır ve Türksat AŞ tarafından işletilir. Bu uydular yaklaşık 35.786 km irtifadaki yer eşzamanlı yörüngede, ekvatorun üzerinde bulunur. Bu yörüngede bir tur tam olarak Dünya'nın kendi dönüşüyle aynı sürer; bu yüzden uydu yerden bakıldığında gökyüzünde sabit durur. Çanak antenlerin bir kez ayarlandıktan sonra hiç oynatılmaması bundandır. Türksat uyduları 42° Doğu ve 31° Doğu gibi yörünge konumlarında hizmet verir. 2024'te fırlatılan Türksat 6A, Türkiye'de geliştirilen ilk haberleşme uydusu olarak önemli bir adım oldu.</p>
<h2>Göktürk ve İMECE yer gözlem uyduları</h2>
<p>Yer gözlem uyduları ise bambaşka bir yörüngede çalışır. Göktürk-2 2012'de, Göktürk-1 2016'da, TÜBİTAK UZAY'ın geliştirdiği İMECE ise 2023'te fırlatıldı. Bu uydular yaklaşık 700 km civarında, güneş eşzamanlı alçak yörüngelerde döner. Güneş eşzamanlı yörünge, uydunun aynı bölgenin üzerinden her gün yaklaşık aynı yerel saatte geçmesini sağlar; böylece görüntüler benzer ışık koşullarında çekilir. Bu uydular kuzeyden güneye ve güneyden kuzeye, kabaca 98 dakikalık turlarla tüm Dünya'yı şeritler hâlinde tarar. Daha önce TÜBİTAK UZAY'ın geliştirdiği RASAT da 2011'de bu türden bir yer gözlem göreviyle fırlatılmıştı.</p>
<div class="table-scroll"><table>
<tr><th>Özellik</th><th>Türksat (haberleşme)</th><th>Göktürk / İMECE (yer gözlem)</th></tr>
<tr><td>Yörünge</td><td>yer eşzamanlı, yaklaşık 35.786 km</td><td>güneş eşzamanlı LEO, yaklaşık 700 km civarı</td></tr>
<tr><td>Bir tur</td><td>bir yıldız günü (yaklaşık 23 sa 56 dk)</td><td>kabaca 98 dakika</td></tr>
<tr><td>Gökyüzündeki hareketi</td><td>sabit durur</td><td>birkaç dakikada gökyüzünü geçer</td></tr>
<tr><td>Görev</td><td>TV, veri, haberleşme</td><td>görüntüleme, haritalama</td></tr>
</table></div>
<h2>Türk uyduları nasıl takip edilir?</h2>
<p>Takip yöntemi yörüngeye göre değişir. Yer eşzamanlı Türksat uydularının konumu zaten sabit olduğu için "nerede" sorusunun cevabı yörünge konumudur; uydu haritasında ekvatorun üzerinde durağan bir nokta olarak görünür. Göktürk ve İMECE gibi alçak yörünge uyduları ise sürekli hareket eder ve Türkiye'nin üzerinden günde birkaç kez farklı saatlerde geçer. Bu uyduların yer izleri, CelesTrak gibi kaynaklarda yayımlanan yörünge elemanlarından SGP4 modeliyle hesaplanabilir.</p>
<p>OrbitGrid'in canlı haritası alçak yörüngedeki yer gözlem uydularına odaklanır; yer eşzamanlı haberleşme uyduları uygulamanın odağında değildir. Uygulamanın asıl gücü bölge analizinde: Türkiye'yi veya 81 ilden birini seçip, yer gözlem uydularının belirli bir dönemde hangi ilin üzerinden kaç kez geçtiğini, en uzun geçiş boşluğunun ne kadar sürdüğünü il bazında görebilirsin.</p>
<h3>Bilmekte fayda var</h3>
<ul>
<li>Yer gözlem uyduları çıplak gözle genellikle sönüktür; alacakaranlıkta karanlık bir gökyüzünde zayıf bir nokta olarak görülebilirler.</li>
<li>Yer eşzamanlı uydular çıplak gözle görülmez; çok uzaktadırlar.</li>
<li>Uyduların teknik ayrıntıları ve görev durumu için Türksat AŞ ve TÜBİTAK UZAY'ın resmi duyuruları en güvenilir kaynaktır.</li>
</ul>""",
     faq=[("Türksat uyduları neden gökyüzünde hareket etmiyor?", "Çünkü yer eşzamanlı yörüngededirler: bir turu Dünya'nın kendi dönüşüyle aynı sürede tamamlarlar ve ekvatorun üzerinde sabit görünürler."),
          ("Göktürk ve İMECE hangi yörüngede?", "Her ikisi de yaklaşık 700 km civarında, güneş eşzamanlı alçak Dünya yörüngesinde döner ve Türkiye'nin üzerinden günde birkaç kez geçer."),
          ("İMECE ne zaman fırlatıldı?", "İMECE, TÜBİTAK UZAY'ın geliştirdiği yer gözlem uydusudur ve 2023'te fırlatıldı."),
          ("Türk uydularını çıplak gözle görebilir miyim?", "Türksat uydularını göremezsin, çok uzaktadırlar. Alçak yörüngedeki yer gözlem uyduları ise uygun bir geçişte sönük bir nokta olarak görülebilir.")],
     related=["leo-meo-geo", "sentinel", "satellite-coverage-heatmap"]),

dict(key="see-satellites-tonight", kind="k2", lang="tr", path="/tr/rehber/bu-gece-uydu-nasil-gorulur/",
     title="Bu Gece Uydu Nasıl Görülür? Çıplak Gözle Gözlem Rehberi",
     desc="Uydu nasıl görülür? Bu gece ISS'i, Starlink'i ve diğer uyduları çıplak gözle görmek için doğru saat, yön, hava koşulları ve uyduyu uçaktan ayırma yolları.",
     h1="Bu gece uydu nasıl görülür?",
     intro="Hiçbir ekipman olmadan, yalnızca doğru saatte ve doğru yöne bakarak uydu görebilirsin. Bu rehber, Türkiye'nin herhangi bir yerinden uydu gözlemek için bilmen gerekenleri adım adım anlatıyor.",
     facts=[],
     shot="1_live",
     body="""<h2>Uydular neden görünür?</h2>
<p>Uydular kendi ışığını üretmez; Güneş ışığını yansıtır. Bu yüzden bir uyduyu görebilmen için iki koşulun aynı anda sağlanması gerekir: senin bulunduğun yerde gökyüzü yeterince karanlık olmalı, uydu ise yüzlerce kilometre yukarıda hâlâ güneş ışığı alıyor olmalı. Bu durum en çok gün batımından sonraki ve gün doğumundan önceki 1-2 saatte gerçekleşir. Gece yarısına doğru alçak yörüngedeki uyduların çoğu Dünya'nın gölgesine girer ve görünmez olur; yaz aylarında ise bu pencere daha uzun sürer.</p>
<h2>Adım adım uydu gözlemi</h2>
<ol class="checks">
<li><b>Bir geçiş tahmini al</b> Bulunduğun il veya ilçe için hangi uydunun hangi saatte, hangi yönden doğacağını ve en fazla kaç derece yükseleceğini öğren.</li>
<li><b>Hava durumuna bak</b> Açık bir gökyüzü şart. Parçalı bulutlarda bile kısa bir geçişi kaçırabilirsin.</li>
<li><b>Karanlık bir yer seç</b> Şehir ışıklarından uzaklaşmak sönük uyduları görmeni sağlar. Şehirdeysen sokak lambalarına sırtını dön.</li>
<li><b>Gözlerini alıştır</b> Ekran ışığından uzak durarak gözlerine 10 dakika ver.</li>
<li><b>Doğru yöne bak</b> Geçişin başladığı yönü (örneğin batı veya kuzeybatı) önceden belirle. Yükseklik açısı için kolunu uzattığında yumruğunun yaklaşık 10° kapladığını unutma.</li>
<li><b>Hareketli, sabit ışığı ara</b> Yıldızların arasında düzgün bir hızla kayan, yanıp sönmeyen bir nokta göreceksin.</li>
</ol>
<h2>Uydu mu, uçak mı, meteor mu?</h2>
<ul>
<li><b>Uydu:</b> Sabit, yanıp sönmeyen bir nokta; birkaç dakikada gökyüzünü düzgünce geçer, ses çıkarmaz.</li>
<li><b>Uçak:</b> Yanıp sönen beyaz ışıklar, genellikle kırmızı ve yeşil seyir lambaları; çoğu zaman uzaktan bir ses.</li>
<li><b>Meteor (kayan yıldız):</b> Bir saniyeden kısa süren, çok hızlı bir çizgi.</li>
</ul>
<h2>Hangi uydular kolay görülür?</h2>
<p>En kolayı ISS'tir: iyi bir geçişte gökyüzünün en parlak yıldızlarından daha parlak görünür. Çin'in Tiangong istasyonu da Türkiye'den sık sık ve rahatça görülür. Yeni fırlatılmış Starlink uyduları birkaç gün boyunca arka arkaya dizilmiş bir ışık treni oluşturur. Bunların dışında, yer gözlem ve hava durumu uyduları gibi pek çok uydu karanlık bir gökyüzünde sönük noktalar olarak görülebilir. GPS ve Türksat uyduları ise çok uzakta oldukları için çıplak gözle görülmez.</p>
<h3>Faydalı ipuçları</h3>
<ul>
<li>Bir uydu gökyüzünün ortasında aniden sönerse Dünya'nın gölgesine girmiştir; bu normaldir.</li>
<li>Dürbün sönük uyduları bulmayı kolaylaştırır ama ISS için gerekmez.</li>
<li>Fotoğraf çekmek için telefonu sabitleyip birkaç saniyelik pozlama yap; uydu bir çizgi olarak görünür.</li>
<li>Ufka yakın geçişler binaların ve ağaçların arkasında kalabilir; yüksek açılı geçişleri tercih et.</li>
</ul>
<h2>Geçiş tahmini nereden alınır?</h2>
<p>Geçiş tahmini, uydunun güncel yörünge verisi ile senin konumunu birleştirerek hesaplanır. OrbitGrid Pro, yerdeki bir gözlem noktası için görünür geçişleri yön, yükseklik açısı ve mesafeyle birlikte verir; ücretsiz canlı haritada ise uyduların şu an nerede olduğunu görebilirsin. Tahmin, herkese açık yörünge verisine dayanır; verinin yaşı arttıkça zaman sapması büyüyebileceği için geçişten kısa süre önce kontrol etmek en iyisidir.</p>""",
     faq=[("Bu gece hangi uyduları görebilirim?", "Bu, konumuna ve saate bağlı. Alacakaranlıkta genellikle birkaç uydu görülebilir; ISS veya Tiangong'un görünür bir geçişi olup olmadığını konumuna özel bir geçiş tahminiyle öğrenebilirsin."),
          ("Uydu görmek için teleskop gerekir mi?", "Hayır. Uyduların çoğu çıplak gözle görülür; teleskop hızlı hareket ettikleri için takip etmeyi zorlaştırır. Dürbün ise sönük uydular için işe yarar."),
          ("Neden gece yarısı uydu göremiyorum?", "Gece yarısına doğru alçak yörüngedeki uyduların çoğu Dünya'nın gölgesindedir ve güneş ışığını yansıtamaz."),
          ("Şehir merkezinden uydu görülür mü?", "ISS ve Tiangong gibi parlak uydular şehirden de görülür. Sönük uydular için ise karanlık bir yer gerekir.")],
     related=["iss", "starlink-train", "satellite-pass-prediction"]),

dict(key="starlink-train", kind="k2", lang="tr", path="/tr/rehber/starlink-treni/",
     title="Starlink Treni Nedir? Gökyüzündeki Işık Dizisi Rehberi",
     desc="Gökyüzünde arka arkaya giden ışıklar ne? Starlink treninin neden oluştuğunu, ne zaman ve nereden görüleceğini, neden birkaç gün içinde kaybolduğunu öğren.",
     h1="Starlink treni nedir ve nasıl görülür?",
     intro="Gökyüzünde aynı hat üzerinde arka arkaya ilerleyen ışık noktaları, büyük olasılıkla yeni fırlatılmış Starlink uydularıdır. Bu görüntüye Starlink treni denir ve yalnızca fırlatmadan sonraki kısa bir dönemde belirgindir.",
     facts=[],
     shot="1_live",
     body="""<h2>Starlink treni neden oluşur?</h2>
<p>SpaceX, Starlink uydularını bir Falcon 9 roketiyle tek seferde onlarca uydu olarak fırlatır. Uydular roketten birbirine çok yakın şekilde ayrılır ve önce alçak bir yörüngeye bırakılır. İlk günlerde hepsi aynı yörüngede, aralarında kısa mesafelerle sıralanmış hâlde ilerler. Yerden bakıldığında bu, gökyüzünü aynı hat üzerinde geçen, birbirini takip eden parlak noktalar olarak görünür. Bu görüntü, 2019'daki ilk büyük fırlatmadan beri pek çok kişiyi şaşırtmış, hatta UFO ihbarlarına yol açmıştır.</p>
<h2>Tren neden birkaç gün sonra kaybolur?</h2>
<p>Fırlatmadan sonra uydular kendi elektrikli itki sistemleriyle yavaş yavaş çalışma yörüngelerine yükselir. Bu süreçte aralarındaki mesafe açılır ve dizi dağılır. Ayrıca uydular çalışma konumuna geçtiğinde, parlaklıklarını azaltmak için güneş panellerinin ve gövdelerinin yönelimini değiştirir. Sonuç olarak tren genellikle fırlatmadan sonraki birkaç gün en belirgin hâlindedir; bir iki hafta içinde ise çıplak gözle görmek çok zorlaşır.</p>
<h2>Türkiye'den Starlink treni nasıl görülür?</h2>
<ol class="checks">
<li><b>Yeni fırlatmaları izle</b> SpaceX'in fırlatma takvimini takip et; tren en iyi fırlatmadan sonraki ilk günlerde görülür.</li>
<li><b>Konumuna özel geçiş saatini öğren</b> Tren her bölgeden her gece geçmez. Doğru saat ve yön için geçiş tahmini şart.</li>
<li><b>Alacakaranlığı seç</b> Gün batımından sonraki veya gün doğumundan önceki saatlerde uydular güneş ışığında, sen karanlıkta olursun.</li>
<li><b>Gökyüzünün geniş bir bölümünü gör</b> Tren birkaç dakika içinde ufuktan ufka geçebilir; açık bir alan seç.</li>
</ol>
<h2>Gördüğüm şey gerçekten Starlink mi?</h2>
<ul>
<li>Işıklar aynı hat üzerinde, eşit veya ona yakın aralıklarla, aynı hızda ilerliyorsa büyük olasılıkla Starlink'tir.</li>
<li>Yanıp sönmüyorlar ve ses çıkarmıyorlar; bu da onları uçaklardan ayırır.</li>
<li>Dizi gökyüzünün ortasında tek tek sönebilir; uydular sırayla Dünya'nın gölgesine giriyordur.</li>
<li>Emin olmak için o anda canlı bir uydu haritasına bakabilirsin.</li>
</ul>
<h2>Starlink trenini haritada izlemek</h2>
<p>Yeni bir fırlatmadan sonra uyduların yörünge verisi yayımlandığında, dizi canlı haritada da açıkça görülür: noktalar aynı yer izi üzerinde art arda ilerler. OrbitGrid, CelesTrak'ın yörünge verisiyle Starlink uydularını SGP4 üzerinden hesaplayarak gösterir; bir uyduya dokunduğunda irtifasını ve verinin yaşını görürsün. Yeni fırlatılan uydularda irtifanın günler içinde nasıl arttığını izlemek, trenin neden dağıldığını da gösterir.</p>
<h3>Dikkat edilecekler</h3>
<ul>
<li>Fırlatmadan hemen sonra yörünge verisi kısa aralıklarla güncellenir; eski veriyle yapılan tahminler birkaç dakika sapabilir.</li>
<li>Uydular yükseldikçe geçiş saatleri değişir; tahmini gözlemden hemen önce yenile.</li>
<li>Hava koşulları ve ışık kirliliği trenin görünürlüğünü doğrudan etkiler.</li>
</ul>""",
     faq=[("Starlink treni her gece görülür mü?", "Hayır. Tren yalnızca yeni bir fırlatmadan sonraki ilk günlerde belirgindir ve her bölgeden her gece geçmez."),
          ("Starlink treni kaç dakika görünür?", "Genellikle birkaç dakika. Uydular ufuktan ufka hızla geçer ve Dünya'nın gölgesine girdiklerinde sırayla kaybolur."),
          ("Starlink treni neden bu kadar parlak?", "Fırlatmadan sonraki ilk günlerde uydular daha alçakta ve parlaklığı azaltan çalışma yönelimine henüz geçmemiş olur."),
          ("Gökyüzündeki ışık dizisi UFO olabilir mi?", "Aynı hatta, aynı hızda ve yanıp sönmeden ilerleyen ışık dizisinin en olası açıklaması yeni fırlatılmış Starlink uydularıdır.")],
     related=["starlink", "see-satellites-tonight", "satellite-pass-prediction"]),

dict(key="leo-meo-geo", kind="k2", lang="tr", path="/tr/rehber/leo-meo-geo-yorungeler/",
     title="LEO, MEO ve GEO Nedir? Uydu Yörünge Türleri Rehberi",
     desc="Alçak, orta ve yer eşzamanlı yörünge arasındaki fark ne? LEO, MEO, GEO, güneş eşzamanlı yörüngeyi ve ISS'ten Türksat'a hangi uydunun nerede olduğunu öğren.",
     h1="LEO, MEO ve GEO: uydu yörüngeleri arasındaki farklar",
     intro="Uydular görevlerine göre çok farklı yüksekliklerde döner: ISS birkaç yüz kilometrede, GPS 20.000 km'nin üzerinde, Türksat ise yaklaşık 36.000 km'de. Bu rehber, yörünge türlerini ve her birinin neden seçildiğini anlatıyor.",
     facts=[],
     shot="1_live",
     body="""<h2>Alçak Dünya yörüngesi (LEO)</h2>
<p>Alçak Dünya yörüngesi kabaca 160 ile 2.000 km arasındaki bölgedir. Buradaki uydular saniyede yaklaşık 7-8 km hızla ilerler ve bir turu yaklaşık 90-127 dakikada tamamlar. ISS, Tiangong, Hubble, Starlink, OneWeb, Iridium ve yer gözlem uydularının çoğu bu bölgededir. LEO'nun avantajı yakınlıktır: görüntüler daha ayrıntılı, sinyal gecikmesi daha kısadır ve fırlatma daha ucuzdur. Dezavantajı ise her uydunun yerden yalnızca birkaç dakika görülmesi ve atmosfer sürtünmesi nedeniyle zamanla alçalmasıdır. Kesintisiz hizmet için çok sayıda uydudan oluşan takımyıldızlar gerekir.</p>
<h3>Güneş eşzamanlı yörünge (SSO)</h3>
<p>LEO'nun özel bir türü olan güneş eşzamanlı yörünge, genellikle 600-800 km civarında ve yaklaşık 97-99° eğimlidir. Bu eğimde Dünya'nın basıklığı yörünge düzlemini yılda bir tur döndürür; uydu her gün aynı bölgenin üzerinden yaklaşık aynı yerel saatte geçer. Sentinel, Landsat, NOAA hava durumu uyduları ve Türkiye'nin Göktürk ve İMECE uyduları bu tür yörüngelerde çalışır.</p>
<h2>Orta Dünya yörüngesi (MEO)</h2>
<p>Orta Dünya yörüngesi, LEO'nun üzerinden yer eşzamanlı yörüngenin altına kadar uzanan geniş bölgedir. En bilinen kullanıcıları seyrüsefer sistemleridir: GPS yaklaşık 20.200 km'de, Galileo yaklaşık 23.200 km'de, GLONASS ise yaklaşık 19.100 km'de döner. Bu yükseklikte bir tur yaklaşık 12 saat sürer ve her uydu Dünya'nın çok geniş bir kısmını görür; bu yüzden küresel kapsama için birkaç düzine uydu yeterlidir.</p>
<h2>Yer eşzamanlı yörünge (GEO)</h2>
<p>Ekvatorun yaklaşık 35.786 km üzerindeki yer eşzamanlı yörüngede bir tur, Dünya'nın kendi dönüşüyle aynı süreyi, yani bir yıldız gününü alır. Bu yüzden uydu yerden bakıldığında gökyüzünde sabit durur. Türksat gibi televizyon ve haberleşme uyduları ile bazı hava durumu uyduları bu yörüngededir. Çanak antenlerin sabit bir noktaya bakması bu sayededir. Dezavantajı uzaklıktır: sinyalin gidip gelmesi saniyenin dörtte biri kadar sürer, bu da internet bağlantılarında fark edilir bir gecikme yaratır.</p>
<div class="table-scroll"><table>
<tr><th>Yörünge</th><th>Yükseklik</th><th>Bir tur</th><th>Örnekler</th></tr>
<tr><td>LEO</td><td>yaklaşık 160-2.000 km</td><td>yaklaşık 90-127 dk</td><td>ISS, Starlink, Iridium, Göktürk</td></tr>
<tr><td>SSO (LEO içinde)</td><td>yaklaşık 600-800 km</td><td>yaklaşık 97-101 dk</td><td>Sentinel, Landsat, İMECE</td></tr>
<tr><td>MEO</td><td>yaklaşık 2.000-35.786 km</td><td>örneğin GPS'te yaklaşık 12 sa</td><td>GPS, Galileo, GLONASS</td></tr>
<tr><td>GEO</td><td>yaklaşık 35.786 km</td><td>yaklaşık 23 sa 56 dk</td><td>Türksat, bazı hava durumu uyduları</td></tr>
</table></div>
<h2>Haritada yörünge farkını görmek</h2>
<p>Yörünge türleri arasındaki farkı en iyi canlı bir haritada görebilirsin. OrbitGrid, alçak yörüngedeki binlerce uyduyu ve GPS uydularını CelesTrak verisiyle SGP4 üzerinden hesaplayarak gösterir. LEO uyduları ekranda hızla kayarken GPS uydularının çok daha yavaş, geniş yer izleri çizdiğini fark edersin. Yer eşzamanlı uydular ise uygulamanın odağında değildir. Kendin denemek istersen, bu sitedeki yörünge hesaplayıcıda farklı irtifalar girerek yörünge süresinin nasıl değiştiğini görebilirsin.</p>""",
     faq=[("LEO, MEO ve GEO arasındaki temel fark ne?", "Yükseklik ve dolayısıyla yörünge süresi. LEO'da bir tur yaklaşık 90-127 dakika, GPS'in bulunduğu MEO'da yaklaşık 12 saat, GEO'da ise bir yıldız günü sürer."),
          ("GPS alçak yörüngede mi?", "Hayır. GPS uyduları yaklaşık 20.200 km'de, orta Dünya yörüngesinde (MEO) döner."),
          ("Türksat uyduları hangi yörüngede?", "Türksat haberleşme uyduları yaklaşık 35.786 km'deki yer eşzamanlı yörüngededir ve gökyüzünde sabit görünür."),
          ("Neden yer gözlem uyduları güneş eşzamanlı yörüngede?", "Çünkü bu yörünge, uydunun aynı bölgenin üzerinden her gün aynı yerel saatte geçmesini sağlar; görüntüler benzer ışık koşullarında çekilir.")],
     related=["gps", "turksat-gokturk", "tle-and-sgp4"]),

dict(key="tle-and-sgp4", kind="k2", lang="tr", path="/tr/rehber/tle-nedir-sgp4/",
     title="TLE Nedir? İki Satırlık Yörünge Verisi ve SGP4 Modeli",
     desc="TLE nedir, nasıl okunur? Uydu takip uygulamalarının kullandığı iki satırlık yörünge elemanlarını, SGP4 modelini, veri yaşını ve doğruluk sınırlarını öğren.",
     h1="TLE nedir? İki satırlık yörünge verisi ve SGP4",
     intro="Uydu takip uygulamalarının neredeyse hepsi aynı temele dayanır: TLE adı verilen iki satırlık yörünge verisi ve bu veriyi konuma çeviren SGP4 modeli. Bu rehber, TLE'nin ne olduğunu, nasıl okunduğunu ve ne kadar güvenilir olduğunu anlatıyor.",
     facts=[],
     shot="4_dashboard",
     body="""<h2>TLE (iki satırlık eleman seti) nedir?</h2>
<p>TLE (Two-Line Element set), bir uydunun belirli bir andaki yörüngesini tanımlayan, sabit biçimli iki satırlık bir metindir. Genellikle üstünde uydunun adını taşıyan bir başlık satırı bulunur. ABD'nin uzay gözetim ağı uyduları radar ve optik sensörlerle izler, bu ölçümlerden yörünge elemanları üretir. CelesTrak gibi kaynaklar bu verileri kategorilere ayırarak herkese açık şekilde yayımlar. Son yıllarda aynı bilgiyi daha esnek biçimde taşıyan OMM (Orbit Mean-Elements Message) formatı da yaygınlaştı.</p>
<h2>Bir TLE neler içerir?</h2>
<ul>
<li><b>Uydu katalog numarası:</b> her nesneye verilen benzersiz numara (örneğin ISS için 25544).</li>
<li><b>Epoch (referans zamanı):</b> elemanların geçerli olduğu an; verinin yaşı buradan hesaplanır.</li>
<li><b>Eğim:</b> yörünge düzleminin ekvatorla yaptığı açı.</li>
<li><b>Yükselen düğümün sağ açıklığı (RAAN):</b> yörünge düzleminin uzaydaki yönelimi.</li>
<li><b>Basıklık (eksantriklik):</b> yörüngenin daireden ne kadar saptığı.</li>
<li><b>Yerberi argümanı ve ortalama anomali:</b> yörüngenin şekli içindeki konum.</li>
<li><b>Ortalama hareket:</b> günde atılan tur sayısı; buradan irtifa ve yörünge süresi çıkar.</li>
<li><b>B* (sürtünme terimi):</b> atmosfer sürtünmesinin etkisini temsil eden katsayı.</li>
</ul>
<h2>SGP4 nedir?</h2>
<p>SGP4 (Simplified General Perturbations 4), TLE verisinden uydunun herhangi bir andaki konumunu ve hızını hesaplayan standart yörünge yayılım modelidir. Model, Dünya'nın basıklığından kaynaklanan etkileri, atmosfer sürtünmesini ve derin uzay uyduları için Ay ve Güneş'in etkilerini basitleştirilmiş biçimde hesaba katar. Önemli nokta şu: TLE'ler SGP4 ile kullanılmak üzere üretilir. Bu yüzden TLE'yi başka bir modelle kullanmak genellikle daha kötü sonuç verir.</p>
<h2>TLE ne kadar doğru?</h2>
<p>Doğruluk, verinin yaşına ve uydunun yörüngesine bağlıdır. Taze bir TLE ile alçak yörüngedeki bir uydunun konumu genellikle birkaç kilometre içinde tahmin edilir. Ancak hata zamanla büyür: atmosfer yoğunluğu güneş etkinliğine göre değiştiği için, birkaç günlük bir TLE alçak uydularda belirgin sapmalara yol açabilir. ISS veya Tiangong gibi istasyonlar ya da yeni fırlatılmış Starlink uyduları manevra yaptığında eski TLE tamamen yanıltıcı hâle gelebilir. Bu yüzden iyi bir takip uygulaması verinin yaşını gösterir.</p>
<ol class="checks">
<li><b>Veri yaşını kontrol et</b> Epoch'tan bu yana geçen süre ne kadar kısaysa tahmin o kadar güvenilirdir.</li>
<li><b>Manevraları hesaba kat</b> İstasyonlar ve yükselen uydular için en yeni veriyi kullan.</li>
<li><b>Hassas işler için başka veri kullan</b> TLE görselleştirme ve geçiş tahmini için yeterlidir; çarpışma analizi veya hassas seyrüsefer için tasarlanmamıştır.</li>
</ol>
<h2>OrbitGrid TLE ve SGP4'ü nasıl kullanır?</h2>
<p>OrbitGrid, yörünge verisini CelesTrak'tan alır ve her uydunun konumunu SGP4 ile her karede yeniden hesaplar. Bir uyduya dokunduğunda yörünge elemanlarını ve verinin ne kadar eski olduğunu görürsün; uygulama veri kaynağını ve SGP4'ün doğruluk sınırlarını açıkça belirtir. Bölge analizlerinde milisaniye hassasiyetinde verilen giriş-çıkış zamanları da bu modelden hesaplanan tahminlerdir; gerçek konumla aradaki fark, verinin tazeliğine bağlıdır.</p>""",
     faq=[("TLE nedir?", "TLE, bir uydunun belirli bir andaki yörüngesini tanımlayan, sabit biçimli iki satırlık bir veri setidir. Uydu takip uygulamaları bu veriyi SGP4 modeliyle konuma çevirir."),
          ("TLE verisini nereden bulabilirim?", "CelesTrak, ABD uzay gözetim ağının ürettiği yörünge verilerini kategorilere ayırarak herkese açık şekilde yayımlar."),
          ("TLE ne sıklıkla güncellenir?", "Uyduya göre değişir; çoğu nesne için günde bir veya birkaç kez yeni veri yayımlanır. Manevra yapan uydular için daha sık güncelleme önemlidir."),
          ("SGP4 ile hesaplanan konum ne kadar doğru?", "Taze veriyle alçak yörünge uydularında genellikle birkaç kilometre içindedir. Veri eskidikçe ve uydu manevra yaptıkça hata büyür.")],
     related=["satellite-pass-prediction", "leo-meo-geo", "space-debris"]),

dict(key="satellite-pass-prediction", kind="k2", lang="tr", path="/tr/rehber/uydu-gecis-tahmini/",
     title="Uydu Geçiş Tahmini: Ne Zaman ve Nereye Bakmalı?",
     desc="Uydu geçiş tahmini nasıl yapılır? Yön, yükseklik açısı, mesafe ve görünürlük koşullarını, tahminin neden sapabildiğini ve Türkiye için geçiş tahmini almayı öğren.",
     h1="Uydu geçiş tahmini: ne zaman ve nereye bakmalı?",
     intro="Bir uyduyu görmek veya ondan sinyal almak için önce ne zaman, hangi yönden geleceğini bilmen gerekir. Geçiş tahmini, uydunun yörünge verisini senin konumunla birleştirerek bu soruların cevabını verir.",
     facts=[],
     shot="5_timeline",
     body="""<h2>Geçiş nedir?</h2>
<p>Bir uydunun yerdeki bir gözlemcinin ufkunun üzerine çıkıp tekrar ufkun altına inmesine geçiş denir. Alçak yörüngedeki bir uydu için bir geçiş genellikle birkaç dakika ile on dakika arasında sürer. Her geçişin üç önemli anı vardır: uydunun ufukta belirdiği an (doğuş), en yüksek noktaya ulaştığı an ve ufkun altına indiği an (batış).</p>
<h2>Bir geçiş tahmininde neler bulunur?</h2>
<ul>
<li><b>Saat:</b> doğuş, en yüksek nokta ve batış zamanları. Saat diliminin doğru olduğundan emin ol; Türkiye saati UTC+3'tür.</li>
<li><b>Yön (azimut):</b> uydunun hangi yönden doğup hangi yöne battığı, örneğin kuzeybatıdan güneydoğuya.</li>
<li><b>Yükseklik açısı (elevasyon):</b> uydunun ufuktan kaç derece yükseğe çıkacağı. 90° tam tepe noktasıdır.</li>
<li><b>Mesafe:</b> gözlemci ile uydu arasındaki uzaklık; uydu tepeye yaklaştıkça kısalır.</li>
</ul>
<h2>Görünür geçiş ile her geçiş aynı şey değil</h2>
<p>Geometrik olarak bir uydu günde birçok kez ufkunun üzerinden geçebilir, ama çıplak gözle görülebilmesi için ek koşullar gerekir. Uydu güneş ışığı almalı, sen ise karanlıkta olmalısın. Bu yüzden görünür geçişler çoğunlukla alacakaranlık saatlerine denk gelir. Radyo ile sinyal almak isteyenler için ise ışık koşulu önemli değildir; geometrik geçişin tamamı kullanılabilir.</p>
<h3>İyi bir geçişi nasıl seçersin?</h3>
<ol class="checks">
<li><b>Yüksek açılı geçişleri tercih et</b> 30°'nin üzerine çıkan geçişler binaların ve ağaçların üzerinde kalır, daha uzun ve parlak görünür.</li>
<li><b>Yönü önceden belirle</b> Pusula uygulamasıyla doğuş yönünü bul ve o tarafı gören bir yer seç.</li>
<li><b>Birkaç dakika erken çık</b> Tahminler küçük sapmalar gösterebilir.</li>
<li><b>Tahmini yenile</b> Özellikle istasyonlar ve yeni fırlatılmış uydular için gözlemden kısa süre önce güncel veriyle kontrol et.</li>
</ol>
<h2>Tahmin neden sapabilir?</h2>
<p>Geçiş tahmini, TLE gibi herkese açık yörünge verilerinin SGP4 modeliyle ileriye doğru hesaplanmasıyla yapılır. Veri eskidikçe, özellikle alçak yörüngede atmosfer sürtünmesindeki değişimler yüzünden, uydunun gerçek konumu tahminden sapar. ISS gibi istasyonların yörünge yükseltme manevraları da eski verilerle yapılan tahminleri geçersiz kılabilir. Bu sapmalar genellikle saniyeler ya da birkaç dakika düzeyindedir, ama kısa bir geçişi kaçırmana yetebilir.</p>
<h2>OrbitGrid ile geçiş tahmini</h2>
<p>OrbitGrid Pro, yerdeki bir gözlem noktası için görünür geçişleri yön, yükseklik açısı ve mesafeyle birlikte tahmin eder. Bunun ötesinde, tek bir nokta yerine bir bölgeyle de çalışabilirsin: Türkiye'yi veya 81 ilden birini seçip hangi uydunun hangi hücreye ne zaman girip çıktığını, geçiş listesini ve aktivite zaman çizelgesini görebilir, saatleri UTC, Türkiye saati veya cihaz saatiyle gösterebilirsin. Sonuçları CSV veya PDF olarak dışa aktarmak da mümkün.</p>""",
     faq=[("Yükseklik açısı ne demek?", "Uydunun ufuktan kaç derece yukarıda göründüğüdür. 0° ufuk çizgisi, 90° tam tepe noktasıdır. Kolunu uzattığında yumruğun yaklaşık 10° kaplar."),
          ("Geçiş tahmini ne kadar önceden yapılabilir?", "Birkaç gün önceden yapılabilir, ama doğruluk zamanla azalır. Alçak yörünge uyduları için gözlemden kısa süre önce güncel veriyle tekrar kontrol etmek en iyisidir."),
          ("Uydu neden tahmin edilen saatte görünmedi?", "Veri eski olabilir, uydu manevra yapmış olabilir ya da uydu geçişin o bölümünde Dünya'nın gölgesinde olabilir. Bulutlar ve ufku kapatan engeller de etkilidir."),
          ("Geçiş saatleri hangi saat diliminde?", "Bu, kullandığın araca bağlı. Karışıklığı önlemek için tahminin UTC mi yoksa yerel saat mi olduğunu kontrol et; Türkiye saati UTC+3'tür.")],
     related=["see-satellites-tonight", "tle-and-sgp4", "ground-track-vs-footprint"]),

dict(key="ground-track-vs-footprint", kind="k2", lang="tr", path="/tr/rehber/yer-izi-ve-kapsama-alani/",
     title="Yer İzi ve Kapsama Alanı: Uydu Haritası Nasıl Okunur?",
     desc="Uydunun yer izi ile kapsama alanı (footprint) arasındaki fark ne? Haritadaki sinüs biçimli çizgileri, görüş çemberini ve irtifanın kapsamaya etkisini öğren.",
     h1="Yer izi ve kapsama alanı: uydu haritasını okumak",
     intro="Bir uydu haritasında iki farklı şey görürsün: uydunun tam altındaki noktanın çizdiği yer izi ve uydunun o anda görebildiği alan. Bu ikisini ayırt etmek, geçişleri ve kapsamayı doğru yorumlamanın anahtarıdır.",
     facts=[],
     shot="1_live",
     body="""<h2>Yer izi (ground track) nedir?</h2>
<p>Yer izi, uydunun tam altındaki noktanın (alt uydu noktası) zaman içinde Dünya yüzeyinde çizdiği yoldur. Düz bir haritada genellikle sinüs dalgasına benzeyen bir çizgi olarak görünür. Bu çizginin ulaştığı en kuzey ve en güney enlemler yörünge eğimine eşittir: ISS için yaklaşık 51,6°, Tiangong için yaklaşık 41,5°, Hubble için 28,5°. Bu yüzden Hubble'ın yer izi Türkiye'ye hiç ulaşmazken ISS'in izi ülkenin tamamını kapsar.</p>
<h3>Yer izi neden her turda kayar?</h3>
<p>Uydu bir turu tamamlarken Dünya da altında döner. Yaklaşık 92 dakikalık bir turda Dünya yaklaşık 23° döndüğü için ISS'in bir sonraki yer izi o kadar batıya kayar. Bu yüzden ardışık turlar farklı bölgelerin üzerinden geçer ve haritada yan yana dizilmiş dalgalar oluşur. Güneş eşzamanlı yer gözlem uydularında ise turlar neredeyse kuzey-güney doğrultusunda, şeritler hâlinde ilerler.</p>
<h2>Kapsama alanı (footprint) nedir?</h2>
<p>Kapsama alanı, uydunun belirli bir anda ufkun üzerinde göründüğü yerlerin oluşturduğu alandır. Haritada genellikle alt uydu noktasının çevresindeki bir çember olarak gösterilir. Çemberin büyüklüğü irtifaya bağlıdır: uydu ne kadar yüksekteyse o kadar geniş bir alanı görür. Ancak pratikte kullanılan alan genellikle daha küçüktür, çünkü ufka çok yakın açılarda sinyal zayıflar ve engeller devreye girer. Bu yüzden iletişim sistemleri, yerdeki terminal için bir asgari yükseklik açısı tanımlar.</p>
<div class="table-scroll"><table>
<tr><th>Uydu</th><th>Yaklaşık irtifa</th><th>Kapsama alanı</th></tr>
<tr><td>ISS</td><td>420 km</td><td>bir ülkeden biraz büyük</td></tr>
<tr><td>Iridium</td><td>780 km</td><td>daha geniş, kıta parçası ölçeğinde</td></tr>
<tr><td>OneWeb</td><td>1.200 km</td><td>Starlink'ten belirgin şekilde geniş</td></tr>
<tr><td>GPS</td><td>20.200 km</td><td>Dünya'nın yaklaşık üçte biri</td></tr>
<tr><td>Yer eşzamanlı</td><td>35.786 km</td><td>Dünya'nın yaklaşık üçte biri ve biraz fazlası</td></tr>
</table></div>
<h2>Görüntüleme şeridi (swath) farklı bir şeydir</h2>
<p>Yer gözlem uydularında bir de görüntüleme şeridi kavramı vardır. Bu, uydunun kamerasının veya radarının yer izinin iki yanında görüntüleyebildiği bant genişliğidir ve kapsama alanından çok daha dardır. Örneğin bir uydunun Türkiye'yi "görmesi" ile Türkiye'nin bir bölümünün görüntüsünü çekmesi aynı şey değildir.</p>
<h2>Bunları haritada görmek</h2>
<p>Canlı bir uydu haritasında bir uyduya dokunduğunda yer izi çizilir ve uydunun nereden geçeceğini önceden görürsün. OrbitGrid, yer izini, irtifayı, hızı ve yörünge elemanlarını CelesTrak verisiyle SGP4 üzerinden hesaplayarak gösterir. Bölge analizinde ise farklı bir yaklaşım kullanılır: seçtiğin alan eşit alanlı km hücrelerine veya satır × sütun ızgarasına bölünür ve uydunun alt noktasının hangi hücreye ne zaman girip çıktığı hesaplanır.</p>
<ul>
<li>Yer izi, bir uydunun hangi bölgelerin tam üzerinden geçeceğini söyler.</li>
<li>Kapsama alanı, uydunun hangi bölgelerden görülebileceğini söyler.</li>
<li>Görüntüleme şeridi, bir yer gözlem uydusunun hangi bandı görüntüleyebileceğini söyler.</li>
</ul>""",
     faq=[("Yer izi ile yörünge aynı şey mi?", "Hayır. Yörünge uydunun uzaydaki yoludur; yer izi ise bu yolun Dünya yüzeyine izdüşümüdür ve Dünya döndüğü için her turda kayar."),
          ("Yer izi neden sinüs dalgası gibi görünüyor?", "Eğik bir yörüngenin düz bir haritaya izdüşümü bu şekli oluşturur. Dalganın tepe noktaları yörünge eğimine karşılık gelen enlemlerdir."),
          ("Yüksek uydular neden daha geniş alanı kapsar?", "Daha yükseğe çıktıkça ufuk çizgisi genişler; uydu Dünya yüzeyinin daha büyük bir kısmını görür."),
          ("Bir uydunun il üzerinden geçmesi görüntü çektiği anlamına mı gelir?", "Hayır. Geçiş geometrik bir olaydır; görüntü alınıp alınmadığı görevin planına ve görüntüleme şeridine bağlıdır.")],
     related=["satellite-coverage-heatmap", "satellite-pass-prediction", "leo-meo-geo"]),

dict(key="satellite-coverage-heatmap", kind="k2", lang="tr", path="/tr/rehber/uydu-kapsama-isi-haritasi/",
     title="Uydu Kapsama Isı Haritası: 81 İlde Geçiş Analizi",
     desc="Hangi ilin üzerinden kaç uydu geçiyor? Izgara tabanlı geçiş analizini, ısı haritalarını, kapsama boşluklarını ve 81 il için il bazında sonuçları öğren.",
     h1="Uydu kapsama ısı haritası: bölge ve ızgara analizi",
     intro="Bir uydunun şu an nerede olduğunu bilmek bir şey, belirli bir bölgenin üzerinden bir hafta boyunca kaç uydunun ne kadar süre geçtiğini bilmek başka bir şeydir. Izgara tabanlı geçiş analizi ve ısı haritaları bu ikinci soruya cevap verir.",
     facts=[],
     shot="2_heatmap",
     body="""<h2>Bölge ve ızgara analizi nedir?</h2>
<p>Bu yöntemde önce bir bölge seçilir: bir ülke, bir il ya da elle çizilen bir alan. Ardından bölge küçük hücrelere bölünür. Belirli bir zaman aralığı boyunca her uydunun alt noktası izlenir ve hangi uydunun hangi hücreye ne zaman girip ne zaman çıktığı kaydedilir. Sonuçta her hücre için geçiş sayısı, benzersiz uydu sayısı ve dolu kalınan toplam süre gibi değerler elde edilir. Bu değerler renklerle haritaya döküldüğünde ısı haritası ortaya çıkar.</p>
<h2>Hücre seçimi neden önemli?</h2>
<ul>
<li><b>Eşit alanlı km hücreleri:</b> her hücre aynı yüzölçümünü temsil eder; farklı enlemlerdeki bölgeleri adil biçimde karşılaştırmak için uygundur.</li>
<li><b>Satır × sütun ızgarası:</b> bölgeyi belirli sayıda parçaya böler; hızlı bir genel bakış için pratiktir.</li>
<li>Küçük hücreler daha ayrıntılı ama daha fazla hesap gerektirir; büyük hücreler daha hızlı ve genel sonuç verir.</li>
</ul>
<h2>Isı haritası ne gösterir?</h2>
<p>Canlı aktivite haritası, o anda hangi hücrelerin üzerinde uydu olduğunu gösterir. Kümülatif ısı haritası ise seçtiğin dönem boyunca biriken değerleri renklendirir. Hangi metriğe baktığın önemlidir: geçiş sayısı, aynı uydunun tekrar tekrar gelmesini de sayar; benzersiz uydu sayısı, bölgeyi kaç farklı uydunun ziyaret ettiğini gösterir; süre ise hücrelerin ne kadar zaman dolu kaldığını ölçer. Kutupsal takımyıldızlarda yüksek enlemlere doğru yoğunluğun arttığını, eğik takımyıldızlarda ise yoğunluğun eğime yakın enlemlerde toplandığını görebilirsin.</p>
<h2>Türkiye ve 81 il için analiz</h2>
<p>OrbitGrid bu tür analiz için tasarlanmıştır. Türkiye'yi, 81 ilden birini, başka bir ülkeyi veya kendi çizdiğin bir alanı seçip eşit alanlı km hücrelerine ya da satır × sütun ızgarasına bölebilirsin. Uygulama, hangi uydunun hangi hücreye girip çıktığını milisaniye hassasiyetinde hesaplar ve il bazında sonuçlar verir: geçiş sayısı, benzersiz uydu, dolu kalınan süre ve en uzun boşluk. Böylece örneğin Edirne ile Hakkari arasında, ya da Karadeniz ile Akdeniz kıyısı arasında bir takımyıldızın yoğunluğu nasıl değişiyor, doğrudan görebilirsin.</p>
<ol class="checks">
<li><b>Bölgeyi seç</b> Türkiye, bir il, başka bir ülke veya çizilmiş bir alan.</li>
<li><b>Izgarayı belirle</b> Eşit alanlı km hücreleri veya satır × sütun.</li>
<li><b>Uyduları ve zaman aralığını seç</b> Örneğin yalnızca Starlink veya birkaç takımyıldızı birlikte, bir gün ya da bir hafta.</li>
<li><b>Sonuçları incele</b> Isı haritası, oynatma, panel, zaman çizelgesi, kapsama boşlukları ve bölge karşılaştırması.</li>
<li><b>Dışa aktar</b> CSV, JSON, GeoJSON, GPX, PNG veya PDF.</li>
</ol>
<p>Analizler, kayıtlı analizler, bölge karşılaştırması ve dışa aktarmalar OrbitGrid Pro'ya dâhildir; bölge ve ızgara seçimi ile oynatma ücretsizdir.</p>
<h2>Sonuçları yorumlarken</h2>
<ul>
<li>Geçiş, uydunun alt noktasının hücreden geçmesidir; hizmet kalitesi veya sinyal gücü anlamına gelmez.</li>
<li>Sonuçlar yörünge verisinden yapılan tahminlerdir; veri yaşı ve SGP4'ün sınırları sonuçları etkiler.</li>
<li>Takımyıldızların uydu sayısı değiştikçe sonuçlar da değişir; karşılaştırmaları güncel veriyle yap.</li>
</ul>""",
     faq=[("Uydu kapsama ısı haritası ne işe yarar?", "Belirli bir bölgenin üzerinden belirli bir sürede kaç uydunun ne sıklıkla ve ne kadar süre geçtiğini görsel olarak gösterir. Takımyıldızları ve bölgeleri karşılaştırmak için kullanılır."),
          ("81 il için ayrı ayrı sonuç alabilir miyim?", "Evet. OrbitGrid'de Türkiye'yi seçtiğinde sonuçları il bazında görebilirsin: geçişler, benzersiz uydular, dolu kalınan süre ve en uzun boşluk."),
          ("Eşit alanlı hücre neden önemli?", "Enlem arttıkça boylam derecelerinin daraldığı için derece tabanlı hücrelerin alanı değişir. Eşit alanlı hücreler farklı bölgeleri adil şekilde karşılaştırmayı sağlar."),
          ("Geçiş sayısı yüksekse internet daha iyi mi olur?", "Doğrudan değil. Geçiş geometrik bir ölçüdür; hizmet kalitesi yer istasyonlarına, kapasiteye ve operatörün ağına da bağlıdır.")],
     related=["ground-track-vs-footprint", "starlink", "best-satellite-tracker-apps"]),

dict(key="space-debris", kind="k2", lang="tr", path="/tr/rehber/uzay-copu/",
     title="Uzay Çöpü Nedir? Yörüngedeki Enkaz ve Çarpışma Riski",
     desc="Uzay çöpü nedir, ne kadar tehlikeli? Yörüngedeki ölü uyduları, roket gövdelerini, parçalanma olaylarını, Kessler sendromunu ve enkazın nasıl izlendiğini öğren.",
     h1="Uzay çöpü: yörüngedeki enkaz ve çarpışma riski",
     intro="Yörüngede yalnızca çalışan uydular yok; ömrünü tamamlamış uydular, roket üst kademeleri ve parçalanmalardan kalan sayısız parça da Dünya'nın çevresinde dolaşıyor. Bu enkaz, uzay faaliyetleri için giderek büyüyen bir risk oluşturuyor.",
     facts=[],
     shot="1_live",
     body="""<h2>Uzay çöpü nedir?</h2>
<p>Uzay çöpü (uzay enkazı), artık işlevi olmayan, insan yapımı her türlü yörünge nesnesidir. Bunlar arasında görevini tamamlamış veya arızalanmış uydular, uyduları yörüngeye taşıdıktan sonra orada kalan roket üst kademeleri, ayrılma sırasında bırakılan parçalar ve en önemlisi, patlama ya da çarpışmalardan kaynaklanan küçük parçacıklar bulunur. İzlenebilen büyüklükteki nesnelerin sayısı on binlerle ifade edilir; izlenemeyecek kadar küçük parçaların sayısı ise çok daha fazladır.</p>
<h2>Neden tehlikeli?</h2>
<p>Alçak Dünya yörüngesinde nesneler saniyede yaklaşık 7-8 km hızla ilerler. İki nesne arasındaki çarpışma hızı saniyede kilometrelerce olabilir. Bu hızda santimetre boyutunda bir parça bile bir uyduya ciddi zarar verebilir. ISS, enkazla çarpışma riski belirli bir eşiği aştığında kaçınma manevraları yapar; bu manevralar istasyonun tarihinde defalarca gerçekleştirildi.</p>
<h3>Önemli olaylar</h3>
<ul>
<li><b>2007:</b> Çin, bir uydusavar testinde kendi eski hava durumu uydusu Fengyun-1C'yi vurdu; binlerce izlenebilir parça oluştu.</li>
<li><b>2009:</b> Çalışan Iridium 33 uydusu ile kullanılmayan Rus Kosmos 2251 uydusu çarpıştı; bu, iki uydu arasındaki ilk büyük kaza olarak kayda geçti.</li>
<li><b>2021:</b> Rusya'nın Kosmos 1408'e yönelik uydusavar testi, ISS mürettebatının önlem olarak sığınmasına neden olan bir enkaz bulutu oluşturdu.</li>
</ul>
<h2>Kessler sendromu</h2>
<p>1978'de NASA bilim insanı Donald Kessler, yörüngedeki nesne yoğunluğu belirli bir düzeyi aştığında çarpışmaların daha fazla enkaz, daha fazla enkazın da daha fazla çarpışma üreteceği bir zincirleme süreç olabileceğini öne sürdü. Bu senaryoya Kessler sendromu denir. Bazı yörünge bölgelerinin uzun vadede kullanılamaz hâle gelme riski, uzay ajanslarının ve operatörlerin enkaz azaltma kurallarına önem vermesinin başlıca nedenidir.</p>
<h2>Enkaz nasıl azaltılır?</h2>
<ol class="checks">
<li><b>Görev sonu planı</b> Alçak yörüngedeki uyduların görev bitiminden sonra makul bir sürede atmosfere girecek şekilde indirilmesi.</li>
<li><b>Mezarlık yörüngesi</b> Yer eşzamanlı uyduların ömrünün sonunda daha yüksek bir yörüngeye taşınması.</li>
<li><b>Pasifleştirme</b> Roket kademelerinde ve uydularda kalan yakıtın ve enerjinin boşaltılarak patlama riskinin azaltılması.</li>
<li><b>Aktif enkaz temizleme</b> Büyük enkaz parçalarını yakalayıp yörüngeden indirmeyi hedefleyen deneysel görevler.</li>
</ol>
<h2>Enkaz nasıl izlenir?</h2>
<p>Uzay gözetim ağları radar ve teleskoplarla yörüngedeki nesneleri izler ve katalog numaraları verir. Bu ölçümlerden üretilen yörünge verilerinin bir kısmı CelesTrak gibi kaynaklarda herkese açık olarak yayımlanır; yayımlanan kategoriler arasında belirli parçalanma olaylarına ait enkaz grupları da bulunur. Uydu takip haritaları bu verileri kullanarak yörüngenin ne kadar kalabalık olduğunu görselleştirebilir. OrbitGrid'in canlı haritası öncelikle Starlink, OneWeb, Iridium, ISS ve yer gözlem uyduları gibi alçak yörünge nesnelerine odaklanır; alçak yörüngenin yoğunluğunu görmek için iyi bir başlangıç noktasıdır. Unutma ki çarpışma riski analizleri, herkese açık TLE verisinden çok daha hassas veri ve yöntemler gerektirir.</p>""",
     faq=[("Uzay çöpü Dünya'ya düşer mi?", "Alçak yörüngedeki enkaz atmosfer sürtünmesiyle zamanla alçalır ve çoğunlukla atmosfere girerken yanar. Büyük nesnelerin bazı parçaları yere ulaşabilir, ancak bunların çoğu okyanuslara veya ıssız bölgelere düşer."),
          ("Yörüngede ne kadar uzay çöpü var?", "İzlenebilen büyüklükte on binlerce nesne var; izlenemeyecek kadar küçük parçaların sayısı ise çok daha fazla. Sayılar sürekli değiştiği için güncel tahminler ESA ve NASA raporlarından takip edilmeli."),
          ("Kessler sendromu nedir?", "Yörüngedeki nesne yoğunluğu arttıkça çarpışmaların zincirleme şekilde daha fazla enkaz üretmesi senaryosudur. 1978'de Donald Kessler tarafından öne sürüldü."),
          ("ISS uzay çöpünden nasıl korunur?", "Büyük ve izlenebilen parçalardan kaçınma manevralarıyla, küçük parçalara karşı ise kritik bölümlerdeki koruyucu kalkanlarla.")],
     related=["tle-and-sgp4", "iss", "leo-meo-geo"]),

dict(key="best-satellite-tracker-apps", kind="k2", lang="tr", path="/tr/rehber/en-iyi-uydu-takip-uygulamalari/",
     title="En İyi Uydu Takip Uygulaması Nasıl Seçilir? Rehber",
     desc="Uydu takip uygulaması seçerken nelere bakmalı? Web haritaları, gökyüzü görünümlü uygulamalar ve analiz araçları; veri kaynağı, doğruluk ve özellik farkları.",
     h1="Uydu takip uygulaması seçmek: hangi yaklaşım sana uygun?",
     intro="Uydu takip araçları ilk bakışta birbirine benzese de farklı sorulara cevap verir: şu an nerede, gökyüzünde nereye bakmalıyım ya da bir bölgenin üzerinden ne sıklıkla geçiyor? Bu rehber, uygulama türlerini ve seçerken dikkat etmen gerekenleri tarafsız şekilde anlatıyor.",
     facts=[],
     shot="4_dashboard",
     body="""<h2>Üç ana yaklaşım</h2>
<h3>1. Web tabanlı uydu haritaları</h3>
<p>Tarayıcıda açılan, uyduların anlık konumunu harita veya küre üzerinde gösteren araçlardır. Kurulum gerektirmez, her cihazda çalışır ve "ISS şu an nerede?" gibi hızlı sorular için idealdir. Genellikle analiz, dışa aktarma veya çevrimdışı kullanım gibi özellikleri sınırlıdır.</p>
<h3>2. Gökyüzü görünümlü uygulamalar</h3>
<p>Telefonun kamerasını ve sensörlerini kullanarak uydunun gökyüzünde nerede olduğunu gösteren, geçiş bildirimleri sunan uygulamalardır. Çıplak gözle gözlem yapmak isteyenler için en pratik seçenektir: telefonu gökyüzüne doğrultup uydunun yolunu görebilirsin. Odak noktaları genellikle tek bir gözlemcinin konumudur.</p>
<h3>3. Analiz araçları</h3>
<p>Bir bölge veya takımyıldız hakkında daha derin sorulara cevap veren araçlardır: belirli bir sürede bir alanın üzerinden kaç uydu geçti, kapsama boşlukları nerede, iki takımyıldız nasıl karşılaştırılır? Bu araçlar öğrenciler, araştırmacılar, uydu internetiyle ilgilenenler ve veriyle çalışmayı sevenler için uygundur.</p>
<h2>Seçerken nelere bakmalı?</h2>
<ol class="checks">
<li><b>Veri kaynağı açık mı?</b> Uygulama yörünge verisini nereden aldığını ve verinin ne kadar eski olduğunu göstermeli.</li>
<li><b>Hangi model kullanılıyor?</b> TLE verisi için standart model SGP4'tür; doğruluk sınırlarının açıkça belirtilmesi bir güven işaretidir.</li>
<li><b>Hangi uydular var?</b> Yalnızca ISS mi, yoksa Starlink, OneWeb, Iridium, GPS ve yer gözlem uyduları da mı?</li>
<li><b>Soruna cevap veriyor mu?</b> Gözlem için geçiş tahmini, araştırma için bölge analizi ve dışa aktarma önemlidir.</li>
<li><b>Dil ve saat dilimi</b> Türkçe arayüz ve Türkiye saatiyle gösterim, günlük kullanımı kolaylaştırır.</li>
<li><b>Gizlilik</b> Hesap açmadan kullanılabilmesi ve konum izninin yalnızca gerektiğinde istenmesi artıdır.</li>
</ol>
<h2>OrbitGrid bu yelpazede nerede duruyor?</h2>
<p>OrbitGrid: Satellite Tracker, Android için bir canlı harita ve analiz aracıdır. Ücretsiz sürümde binlerce alçak yörünge uydusunu canlı haritada izleyebilir, bir uyduya dokunup yer izini, irtifasını, hızını, yörünge elemanlarını ve veri yaşını görebilir, bölge ve ızgara seçip oynatma yapabilirsin. OrbitGrid Pro (haftalık veya yıllık abonelik) ise geçiş analizlerini, kayıtlı analizleri, gözlemci için geçiş tahminini (yön, yükseklik açısı, mesafe), bölge karşılaştırmasını ve CSV, JSON, GeoJSON, GPX, PNG, PDF dışa aktarmalarını açar. Uygulama Türkçe ve İngilizce kullanılabilir, Türkiye'nin 81 ili için il bazında analiz sunar, hesap gerektirmez ve verisini CelesTrak'tan alır.</p>
<div class="table-scroll"><table>
<tr><th>İhtiyaç</th><th>Uygun yaklaşım</th></tr>
<tr><td>ISS şu an nerede?</td><td>web haritası veya canlı harita uygulaması</td></tr>
<tr><td>Bu gece nereye bakmalıyım?</td><td>gökyüzü görünümlü uygulama veya gözlemci geçiş tahmini</td></tr>
<tr><td>İlimin üzerinden haftada kaç Starlink geçiyor?</td><td>bölge ve ızgara analizi aracı</td></tr>
<tr><td>Verileri raporda kullanmak</td><td>dışa aktarma sunan analiz aracı</td></tr>
</table></div>
<h2>Dürüst bir not</h2>
<p>OrbitGrid'in şu an iPhone sürümü yok; yalnızca Android'de çalışır. Ayrıca odak noktası alçak yörünge uydularıdır; yer eşzamanlı haberleşme uydularını izlemek veya telefonu gökyüzüne doğrultarak gözlem yapmak istiyorsan farklı bir araç türü sana daha uygun olabilir. Hangi aracı seçersen seç, tüm konum ve geçiş bilgilerinin herkese açık yörünge verisinden yapılan tahminler olduğunu unutma.</p>""",
     faq=[("Ücretsiz uydu takip uygulaması var mı?", "Evet, pek çok web haritası ve uygulama ücretsiz temel takip sunar. OrbitGrid'de de canlı harita, uydu ayrıntıları, bölge seçimi ve oynatma ücretsizdir."),
          ("Uydu takip uygulaması internet olmadan çalışır mı?", "Konum hesabı cihazda yapılabilir, ama güncel yörünge verisini indirmek için internet gerekir. Veri eskidikçe doğruluk azalır."),
          ("En doğru uydu takip uygulaması hangisi?", "TLE ve SGP4 kullanan uygulamaların doğruluğu büyük ölçüde verinin tazeliğine bağlıdır. Veri kaynağını ve yaşını gösteren bir uygulama seçmek en güvenli yoldur."),
          ("OrbitGrid iPhone'da var mı?", "Hayır, OrbitGrid şu an yalnızca Android'de, Google Play üzerinden sunuluyor.")],
     related=["satellite-coverage-heatmap", "satellite-pass-prediction", "tle-and-sgp4"]),
]
