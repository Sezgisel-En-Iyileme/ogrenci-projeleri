SEZGİSEL EN İYİLEME DERSİ PROJE KONULARI

Bu proje ödevinizdeki amacınız her zaman en iyi çözümü bulmak değil problemi genetik algoritmaya uygun biçimde modellemek, algoritmayı uygulamak ve sonuçlarını yorumlamaktır.

Rapor düzeniniz aşağıdaki gibi olmalıdır:
1.	Problemin tanımı: Çözülmek istenen problem, amacı ve kullanım alanı. Burada probleminizi net bir şekilde tanımlayınız. Gereksiz bilgilerden kaçınınız.
2.	Veriler ve varsayımlar: Kullanılan veriler, kısıtlar ve problemi basitleştiren kabuller. Tanımladığınız problemin matematiksel modelini ve veri setlerinizi açıklayınız. 
3.	Genetik algoritma modeli: Kromozom yapısı, başlangıç popülasyonu, uygunluk fonksiyonu, seçilim, çaprazlama ve mutasyon yöntemleri. Bu bölümde örnek bir kromozom üzerinde seçim, çaprazlama ve mutasyon adımları ayrıntılı bir şekilde gösterilmesi gerekmektedir.
4.	Uygulama ve deneyler: Parametreler, durdurma koşulu ve farklı çalıştırmalardan (koşumlardan) elde edilen sonuçlar.
5.	Sonuçların değerlendirilmesi: Bulunan çözümün kalitesi, kısıtları karşılayıp karşılamadığı ve parametrelerin etkisi.
Çalışmanızda en iyi çözümün görselleştirilmesi, nesillere göre uygunluk değişiminin çizilmesi (uygunluk eğrisi grafiği) ve basit bir referans yöntemle karşılaştırma yapılması beklenebilir.

Çalışma Düzeni

En fazla iki kişilik gruplar halinde aşağıda verilen konulardan bir tanesini seçmeniz gerekmektedir. Gruplardan yer alan isimleri ve konunuzu aşağıdaki linke tanımlamanız gerekmektedir. Sunum tarihleri daha sonra bu linkten duyurulacaktır.
https://docs.google.com/spreadsheets/d/1X8rfn24HRLW4dAaEfFaa4aSNWGqwa0iQ3nHXqvlRL6Y/edit?usp=sharing

Kullanılacak Yazılım ve Kütüphane İzinleri

Algoritmanızı bildiğiniz bir kodlama dilinde kullanabilirsiniz. Ancak hazır kütüphane kullanılmayacaktır. Algoritmanızda kromozom, başlangıç popülasyonu, uygunluk fonksiyonu, seçim, çaprazlama ve mutasyon sınıflarınızı oluşturarak açıklamalarını yazınız.

Veri Setleri

Projenizde seçtiğiniz konuya ait veri setinizi kendiniz üretebilir ya da mevcut literatürden (kaynak belirterek) alabilirsiniz. Sonuçlarınızın tekrarlanabilirliği için algoritmanızda random seed (rastgelelik tohumu) sabitlemeniz önerilmektedir.

Proje Teslim Formatı ve Kaynak Kodlar

Projenizi daha sonra açıklanacak olan teslim tarihinde fiziksel olarak teslim etmeniz gerekmektedir. Kaynak kodlarınızı aşağıda paylaşacağım GitHub linkine eklemeniz gerekmektedir. Proje kodunuzun çalışır olması raporunuzu doğrulayabilmem adına gereklidir ve bu konuda sorumluluk öğrenciye aittir.

Konular

1)Sırt Çantası Problemi

Problemin amacı:

Ağırlık kapasitesi sınırlı bir çantaya, toplam değeri mümkün olduğunca yüksek olacak şekilde eşya seçilmesi amaçlanmaktadır. Her eşya ya alınır ya da alınmaz.

Önerilen kapsam ve veriler:

Ağırlığı ve değeri bilinen 20–30 eşya kullanılmalıdır. Her eşyadan yalnızca bir adet bulunduğu kabul edilmelidir.

Öğrenciden istenenler:

	Eşyaların seçilip seçilmediğini gösteren ikili kromozom yapısı kullanmak.
	Toplam ağırlık ve toplam değeri hesaplamak.
	Kapasiteyi aşan çözümler için ceza veya onarım yöntemi geliştirmek.
	Sonucu karşılaştırabilmek.
  
Raporda tartışılacak örnek sorular:

Kapasite aşımı için verilen ceza çok küçük veya çok büyük olduğunda algoritmanın davranışı nasıl değişir?
Seçim yöntemini değiştirsek sonuç nasıl değişir?
Algoritma parametrelere ne kadar duyarlı?

2)Ders Çalışma Programı Oluşturma

Problemin amacı:

Bir öğrencinin haftalık çalışma zamanını dersler arasında dağıtarak önemli derslere yeterli süre ayırması ve günlük çalışma yükünü dengelemesi amaçlanmaktadır.
Önerilen kapsam ve veriler:
5–6 ders, yedi gün ve birer saatlik çalışma blokları kullanılabilir. Her ders için önem puanı ve haftalık hedef çalışma süresi belirlenmelidir. Günlük en fazla çalışma süresi sabit tutulmalıdır.

Öğrenciden istenenler:

	Çalışma bloklarına ders atayan bir kromozom yapısı oluşturmak.
	Derslerin hedef sürelerinden sapmayı ve günlük yük dengesizliğini ölçmek.
	Günlük süre sınırını aşan programları engellemek veya cezalandırmak.
	En iyi programı haftalık takvim şeklinde sunmak.
	Sonucu derslere eşit süre ayıran bir programla karşılaştırmak.

Raporda tartışılacak temel soru:

Derslerin önem puanları değiştirildiğinde oluşturulan program nasıl değişmektedir?
	
3)Sınav Takvimi Hazırlama

Problemin amacı:

Sınavların, ortak öğrencisi bulunan dersler çakışmayacak şekilde zaman dilimlerine yerleştirilmesi amaçlanmaktadır. Ayrıca öğrencilerin sınavlarının mümkün olduğunca günlere yayılması istenmektedir.

Önerilen kapsam ve veriler:

8–10 ders, beş sınav günü ve günde iki zaman dilimi kullanılabilir. Hangi derslerin ortak öğrencisi bulunduğu bir çakışma tablosuyla verilmelidir. Sınıf ve gözetmen planlaması kapsam dışında tutulabilir.

Öğrenciden istenenler:

	Her sınava bir zaman dilimi atayan kromozom yapısı tasarlamak.
	Aynı zaman dilimine yerleştirilen çakışmalı sınavları belirlemek.
	Zorunlu çakışma koşulu ile sınavları günlere yayma hedefini ayrı değerlendirmek.
	En iyi sınav takvimini tablo halinde göstermek.
	Sonucu rastgele bir atama veya basit sıralı yerleştirme yöntemiyle karşılaştırmak.

Raporda tartışılacak temel soru:

Bir takvimin geçerli olması ile öğrenciler açısından dengeli olması arasındaki fark nedir?
	
4)Personel Vardiya Planlama

Problemin amacı:

Bir işletmenin vardiya ihtiyacını karşılayacak ve çalışanlar arasındaki iş yükünü dengeleyecek haftalık bir plan hazırlamaktır.

Önerilen kapsam ve veriler:

8–10 personel, yedi gün ve günde iki vardiya kullanılabilir. Her vardiya için gerekli personel sayısı ve her personelin çalışamayacağı günler verilmelidir. Bir personel aynı gün en fazla bir vardiyada çalışmalıdır.

Öğrenciden istenenler:

	Personel–gün atamalarını temsil eden kromozom yapısı oluşturmak.
	Eksik personel, uygun olmayan gün ataması ve haftalık çalışma sınırı ihlallerini hesaplamak.
	Personellerin toplam vardiya sayıları arasındaki farkı azaltmak.
	Haftalık vardiya çizelgesini ve kişi başına vardiya sayılarını sunmak.
	Sonucu basit bir atama yöntemiyle karşılaştırmak.

Raporda tartışılacak temel soru:

Personel ihtiyacını karşılamak ile çalışma yükünü eşitlemek çatıştığında uygunluk fonksiyonu nasıl davranmalıdır?
	
5)İşlerin Makinelere Atanması

Problemin amacı:

İşlem süreleri bilinen işleri makinelere dağıtarak bütün işlerin tamamlanması için gereken süreyi azaltmaktır.

Önerilen kapsam ve veriler:

15–20 bağımsız iş ve aynı hızda çalışan üç makine kullanılmalıdır. Her iş tek bir makinede, bölünmeden tamamlanacaktır. İşler arasında öncelik ilişkisi olmayacaktır.

Öğrenciden istenenler:

	Her işin hangi makineye atanacağını gösteren kromozom oluşturmak.
	Her makinenin toplam çalışma süresini hesaplamak.
	En yüksek makine yükünü en aza indiren uygunluk fonksiyonu tanımlamak.
	İş dağılımını zaman çizelgesi veya makine yükü grafiğiyle göstermek.
	Sonucu her işi o anda en az yüklü makineye atayan bir yöntemle karşılaştırmak.
  
Raporda tartışılacak temel soru:

Toplam işlem süresi sabitken işlerin makinelere dağılımı neden tamamlanma süresini değiştirmektedir?

6)Reklam Bütçesi Dağıtımı

Problemin amacı:

Bir reklam bütçesini farklı kanallara dağıtarak beklenen toplam erişimi artırmaktır.

Önerilen kapsam ve veriler:

Dört reklam kanalı ve sabit büyüklükte bütçe birimleri kullanılmalıdır. Her kanal için farklı bütçe seviyelerinde beklenen erişim değerleri bir tabloyla verilmelidir. Hesaplamayı basitleştirmek için kanalların erişimlerinin toplanabildiği varsayılmalıdır.

Öğrenciden istenenler:

	Her kanala ayrılan bütçe birimini gösteren kromozom oluşturmak.
	Toplam bütçe sınırını korumak.
	Verilen tablodan beklenen toplam erişimi hesaplamak.
	En iyi bütçe dağılımını grafikle göstermek.
	Sonucu bütçeyi dört kanala eşit dağıtan yöntemle karşılaştırmak.
  
Raporda tartışılacak temel soru:

Bir kanala ayrılan bütçe arttıkça ek erişim azalırsa algoritmanın bütçe dağılımı nasıl değişir?

7)Haftalık Yemek Menüsü Planlama

Problemin amacı:

Belirlenmiş besin hedeflerine yaklaşan, maliyeti uygun ve yeterli çeşitliliğe sahip bir menü oluşturmaktır.

Önerilen kapsam ve veriler:

15–20 hazır yemek seçeneği arasından beş gün için birer öğün seçilmelidir. Yemeklerin örnek maliyet, enerji ve protein değerleri verilmelidir. Bu değerler, kişiye özel beslenme önerisi olarak değil, bir optimizasyon veri kümesi olarak kullanılmalıdır.

Öğrenciden istenenler:

	Her gün seçilecek yemeği temsil eden kromozom oluşturmak.
	Toplam maliyeti ve besin hedeflerinden sapmayı hesaplamak.
	Aynı yemeğin aşırı tekrarını cezalandırmak.
	En iyi menüyü ve toplam değerlerini tabloyla sunmak.
	Sonucu yalnızca en ucuz yemekleri seçen bir menüyle karşılaştırmak.
  
Raporda tartışılacak temel soru:

Maliyet, hedeflere uygunluk ve çeşitlilik arasında nasıl bir denge kurulmalıdır?

8)İki Değişkenli Fonksiyon Optimizasyonu

Problemin amacı:

Belirli sınırlar içindeki iki değişkenin değerlerini seçerek matematiksel bir fonksiyonun en küçük değerini bulmaktır.

Önerilen kapsam ve veriler:

Birden fazla yerel minimum içeren şu fonksiyon kullanılabilir:

 f(x,y)=20+x^2+y^2-10cos(2πx)-10cos(2πy)
 
Değişkenler [-5.12 ,5.12] aralığında tutulmalıdır. Bu fonksiyonun en küçük değeri x=0,y=0 noktasında sıfırdır.

Öğrenciden istenenler:

	x ve y değerlerini gerçek sayılı kromozomla temsil etmek.
	Çaprazlama ve mutasyon sonrasında değişkenleri izin verilen aralıkta tutmak.
	Farklı mutasyon oranlarında elde edilen sonuçları karşılaştırmak.
	En iyi çözümün konumunu kontur grafiği üzerinde göstermek.
	Bulunan sonucu bilinen minimumla karşılaştırmak.
  
Raporda tartışılacak temel soru:

Mutasyon oranı çok düşük olduğunda algoritma yerel bir minimum çevresinde kalabilir mi?
	
9)Depoda Ürün Yerleşimi

Problemin amacı:

Sık kullanılan ürünleri erişimi kolay konumlara yerleştirerek ürün toplama sırasında kat edilen tahmini mesafeyi azaltmaktır.
Önerilen kapsam ve veriler:
10–15 ürün ve aynı sayıda raf konumu kullanılmalıdır. Her ürün bir raf yeri kaplamalıdır. Ürünlerin alınma sıklıkları ve rafların depo girişine uzaklıkları verilmelidir.

Öğrenciden istenenler:

	Ürünlerin raflara yerleşimini temsil eden bir kromozom oluşturmak.
	Her ürün için alınma sıklığı ile erişim mesafesini birlikte değerlendiren maliyet fonksiyonu kurmak.
	Aynı rafa birden fazla ürün atanmasını önlemek.
	Başlangıç yerleşimini ve en iyi yerleşimi görsel olarak sunmak.
	Sonucu rastgele yerleşimle ve sık kullanılan ürünü en yakın rafa koyan yöntemle karşılaştırmak.

Raporda tartışılacak temel soru:

Bu basitleştirilmiş problemde sıklığa göre sıralama yöntemi zaten iyi bir çözüm veriyorsa genetik algoritmanın katkısı nasıl değerlendirilmelidir?
	
10)Küçük Ölçekli Araç Rotalama Problemi 

Problemin amacı:

Bir depodan çıkan araçların müşterilere teslimat yaparken kat ettiği toplam mesafeyi azaltmaktır.

Önerilen kapsam ve veriler:

İki araç ve 8–10 müşteri kullanılmalıdır. Her müşterinin konumu ve teslimat talebi bilinmelidir. Araç kapasiteleri sabit olmalı ve her müşteri yalnızca bir araç tarafından ziyaret edilmelidir. Teslimat saatleri kapsam dışında tutulmalıdır.

Öğrenciden istenenler:

	Müşterilerin araçlara dağılımını ve ziyaret sırasını gösteren bir çözüm yapısı oluşturmak.
	Araçların depodan çıkıp depoya dönmesini sağlamak.
	Kapasite aşımını engellemek veya cezalandırmak.
	Her aracın rotasını ve taşıdığı toplam yükü göstermek.
	Sonucu müşterileri yakınlıklarına göre gruplandıran basit bir yöntemle karşılaştırmak.
  
Raporda tartışılacak temel soru:

Kısa rota elde etmek ile araç kapasitesini aşmamak neden birlikte değerlendirilmelidir?

