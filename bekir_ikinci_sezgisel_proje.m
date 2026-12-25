%% 2026-2027 Sezgisel Eniyileme Proje Ödevi
%% Bekir İKİNCİ 2411011857


%% Dosya çalışmaması halinde dosya adını bipro vb. kısa isim yapınız!!!


%% Sınav Takvimi - Genetik Algoritma
clear; clc; close all;

% random seed üreteci.
rng(42, 'twister'); % Her çalıştırmada aynı sonuçları almak için sabit tohum

% 10 ders, 5 farklı günde sabah ve öğle olmak üzere iki zaman periyodunda
% sınav takvimi yapılacaktır.
% Çözüm tam sayılı kodlama ile yapılacaktır.
% Basamaklar, dersleri ifade etmektedir
% Sayılar zaman periyodunu ifade edecektir.

%% Dersler = [d1,d2,d3,d4,d5,d6,d7,d8,d9,d10]
% [d1,d2,d3...,d10]=[1.ders 2.ders ... 10.ders]

%% Zaman Periyotları [1,2,3,4,5,6,7,8,9,10]
% 1=Ptesi sabah, 2=Ptesi öğle
% 3=Salı sabah, 4=Salı öğle ...
% 9=Cuma sabah,10=Cuma öğle

% [d1,d2,d3,d4,d5,d6,d7,d8,d9,d10]=[1,2,3,4,5,6,7,8,9,10]

%% Uygunluk Fonksiyonu
% Takvimin oluşturulmasında 2 etmen önem arz etmektedir. Önem derecesine göre:
% 1.Derslerin hafta içerisinde dengeli dağılması:
%   Aynı öğrenci grubuna ait derlerin aynı periyota konulmaması,
%   Aynı öğrenci grubuna ait derslerin aynı gün içerisine konulmaması,
% 2.Aynı öğrenci grubuna ait derslerin peşpeşe günlere konulması.

% Dengeli: Çakışmalı bir takvim yapılması durumu
% Geçerli: Çakışmasız bir takvim yapılması durumu (her periyota bir ders)

% Uygunluk fonksiyonu: En küçük F = SUM ceza
% Cezaların en yüksekten en düşük puana göre sıralaması:
% ceza1: Çakışan derslerin aynı periyota konulması
% ceza2: Çakışan derslerin peşpeşe periyota konulması
% ceza3: Çakışan derslerin peşpeşe günlere konulması

%% Sınav Takvimi Genetik Algoritması - 1.1 PARAMETRELER
N_courses = 10; % Number of courses, ders sayısı
N_days = 5;     % Number of days, gün sayısı
N_periots = 2;  % Number of periots, periyot sayısı
N_tperiots = N_periots*N_days;  % Number of total periots, toplam periyot sayısı

N_generations = 200; % Number of generations, nesil/iterasyon sayısı
P_crossover = 0.74;  % Possibility of crossover, çaprazlama ihtimali
P_mutation = 0.05;   % Possibility of mutation, mutasyon şansı

W_penalty1 = 5; % Weight of penalty, ceza1in ağırlık puanı
W_penalty2 = 4; % Weight of penalty, ceza2nin ağırlık puanı
W_penalty3 = 3;  % Weight of penalty, ceza3ün ağılık puanı

% fitness_value, uygunluk fonksiyonu değeri
% N_penalty, number of penalty ceza sayıların toplamı
% N_overlaps, number of overlaps aynı periyotta çakışma sayısı
% N_samedays, number of somedays aynı güne gelen çakışan ders sayısı
% N_nextdays, numver of nextdays peşpeşe günlere gelen çakışan ders sayısı
% S_pop, size of population popülasyon boyutu
% spop, başlangıç çözümü
% new_pop, çaprazlanma sonucu oluşan kromozom

%% Sınav Takvimi Genetik Algoritması - 1.2 UYGUNLUK FONKSİYONU
% Fonksiyon tanımı en sonda

%% Sınav Takvimi Genetik Algoritma - 1.3 ÇAKIŞMA MATRİSİ BELİRLEME
% C, çakışma matrisi 10x10
% Çakışma matrisi örnekleri:

    % Az çakışan matris (10 çakışan çift - %22.2 yoğunluk)
% Aynı öğrencilerin aldığı dersler(çakışanlar):
% D1-D2 D1-D3, D2-D4, D3-D4, D4-D2 D4-D3, D5-D6 D5-D7, D6-D5 D6-D8,
% D7-D5 D7-D9, D8-D6 D8-D10, D9-D7 D9-D10, D10-D8 D10-D9
C_az = [
    0 1 1 0 0 0 0 0 0 0;
    1 0 0 1 0 0 0 0 0 0;
    1 0 0 1 0 0 0 0 0 0;
    0 1 1 0 0 0 0 0 0 0;
    0 0 0 0 0 1 1 0 0 0;
    0 0 0 0 1 0 0 1 0 0;
    0 0 0 0 1 0 0 0 1 0;
    0 0 0 0 0 1 0 0 0 1;
    0 0 0 0 0 0 1 0 0 1;
    0 0 0 0 0 0 0 1 1 0
];


    % Orta çakışan matris (22 çakışan çift - %48.9 yoğunluk)
% D1-D2 D1-D3 D1-D4 D1-D9, D2-D3 D2-D4 D2-D5 D2-D9, D3-D4 D3-D10,
% D4-D7 D4-D8, D5-D6 D5-D7 D5-D8 D5-D9, D6-D7 D6-D8 D6-D10,
% D7-D8 D7-D10, D9-D10
C_orta = [
    0 1 1 1 0 0 0 0 1 0;
    1 0 1 1 1 0 0 0 1 0;
    1 1 0 1 0 0 0 0 0 1;
    1 1 1 0 0 0 1 1 0 0;
    0 1 0 0 0 1 1 1 1 0;
    0 0 0 0 1 0 1 1 0 1;
    0 0 0 1 1 1 0 1 0 1;
    0 0 0 1 1 1 1 0 0 0;
    1 1 0 0 1 0 0 0 0 1;
    0 0 1 0 0 1 1 0 1 0
];

    % Çok çakışan matris (33 çakışan çift - %73.3 yoğunluk)
% D1-D2 D1-D3 D1-D4 D1-D5 D1-D6 D1-D9, D2-D3 D2-D4 D2-D5 D2-D7 D2-D9,
% D3-D4 D3-D7 D3-D8 D3-D10, D4-D6 D4-D7 D4-D8, D5-D6 D5-D7 D5-D8 D5-D9 D5-D10,
% D6-D7 D6-D8 D6-D9 D6-D10, D7-D8 D7-D9 D7-D10, D8-D9 D8-D10, D9-D10
C_cok = [
    0 1 1 1 1 1 0 0 1 0;
    1 0 1 1 1 0 1 0 1 0;
    1 1 0 1 0 0 1 1 0 1;
    1 1 1 0 0 1 1 1 0 0;
    1 1 0 0 0 1 1 1 1 1;
    1 0 0 1 1 0 1 1 1 1;
    0 1 1 1 1 1 0 1 1 1;
    0 0 1 1 1 1 1 0 1 1;
    1 1 0 0 1 1 1 1 0 1;
    0 0 1 0 1 1 1 1 1 0
];

% Kullanacağımız C matrisi çakışmaları gösterecek.
% C_az, C_orta, C_cok matrisleri sırasıyla denenecek.
C = C_orta;

%% Sınav Takvimi Genetik Algoritma - 1.4 BAŞLANGIÇ POPÜLASYONU
% spop, Start population başlangıç popülasyonu
% K-sayı

pop = [
     1  8  7  5  5  9  1  7  3  1; % K1
     6 10  8  8  8  8  6  2  9  5; % K2
     6  4  2 10  8  7  5  9  6  5; % K3
     5  3  1  6  9  1  9  9  3  7; % K4
     2  8  8  4  1 10  5  9  7  8; % K5
     8  2  4  5  5  1  6  2  8  7; % K6
    10  8  4 10  5  4 10  4  1  5; % K7
     8  2  5  2  7  5  4  3  6  7; % K8
    10  5  2  9  7  8  1  4  8  9; % K9
     5  9  9  4  9  3  3  7  7  2; % K10
     9  2  9  1  8  8  8  7  5  8; % K11
     3  8  6  5  6  6  1  2  3  2; % K12
     5  7  7  5  9  6  1  8  6  7; % K13
     6  6  1  6  8  4  7  1  4  5; % K14
    10  3  3  5 10  9  1  3  9  1; % K15
     9  3 10  3  5  7  2  6  6  8; % K16
    10  7  5  5  5  9  4  2  4  1; % K17
     2  1  8  8  7  5  8  2 10  6; % K18
    10  2  5  7  5  5  2  4  3  4; % K19
     7  7  7  4 10  1  4  2  4 10; % K20
     4 10  5  7  5  3  8 10  3  8; % K21
     3  8  8  5  8  3  1  1  5 10; % K22
     2  5  8  3  8  4  9  6  6  2; % K23
     5  9  1  8  5  8  7  5  4  7; % K24
     2  6  1  7  7  1  8  5  8  1; % K25
     2  5  2  4  7  2  7  2  2  6; % K26
     8  2  3 10 10  6  5  4  7  6; % K27
     3  1  2 10  5  5  5  8  1  1; % K28
     3  5  7  5  5 10  2  6  6  5; % K29
     9  3 10  4  6  6  9  5  3  1; % K30
     4  9  1  9  6  2  4  6  4  2; % K31
     7  7  2  3  3  7  8  8 10  8; % K32
     4  2  7 10 10  3  3  1  2  6; % K33
     6  4  4  9  5  9 10  4  3 10; % K34
     7  3  7  6 10  3 10 10  2  2; % K35
     6  1  3  5 10 10  2  9  1  8; % K36
     9  9  3  9  2  6  5  4  1  8; % K37
     4  7  5  4  9  1  8  8  4  3; % K38
     1 10 10  3  1  2  1  9  9  2; % K39
     8  2  4  6  8  9  1  2  3  4; % K40
    10  8  4 10  5  6  5  2 10  1; % K41
     2  3  3  2  1  7 10  2  3  6; % K42
    10  7  8  6  5  2  9  9  1  8; % K43
     1  8  9  2  5  2  6 10  1  4; % K44
    10  4  2  5  6  7  4 10  6  3; % K45
    10 10  5  1  6  6  2  7  9  2; % K46
     8  2  8  5  1 10  2  6  2 10; % K47
     8  9  5  5  7  8  9  1  7  2; % K48
     3  9  3  8  5  3  4  6  8  7; % K49
    10  9  8  7  3  5  2  4 10  5  % K50
];

% S_pop, size of population popülasyon boyutu
% Her iterasyonda/nesilde popülasyon boyutu sabit kalsın diye:
S_pop = size(pop,1);

%% Sınav Takvimi Genetik Algoritma - 1.5 Nesilleri Tarama

% Ceza sıralaması için başlangıç cezasını max alıyoruz.
% En iyi kromozomu sıfır satır vektörü alıyoruz.
best_penalty = inf;
best_csome   = zeros(1, N_courses); % en iyi çözüm = [0,0,0,0,0,0,0,0,0,0]
en_iyi_detay = struct('penalty1', 0, 'penalty2', 0, 'penalty3', 0);


% En iyi nesil matrisi
% Genlerin ortalama matrisi
gen_best = zeros(N_generations, 1);
gen_mean = zeros(N_generations, 1);



% Her bir nesildeki kromozomların cezalarını değerlendirme
%% _________________________TUM NESILLERI ARAMA____________________________
for nesil=1:N_generations
    
    % Ceza sütun vektörleri penalty= [15,10,5...]T
    penaltys = zeros(S_pop, 1); % Tüm cezaların sayısının matrisi
    penalty1 = zeros(S_pop, 1); % Ceza1 sayısının matrisi
    penalty2 = zeros(S_pop, 1); % Ceza2 sayısının matrisi
    penalty3 = zeros(S_pop, 1); % Ceza3 sayısının matrisi

    %A) /// Ceza/Uygunluk Fonksiyonu Çalışması ///_________________________
    % Satırları sırası ile tarar
    % Eldeki neslin cezasılarını bulur.
    % spop satır s= kromozom s= S_pop baş. kromozom s= pop_boyutu
    for k = 1:S_pop
        [penaltys(k), penalty1(k), penalty2(k), penalty3(k)]= ...
            fittnesF(pop(k,:), C, W_penalty1, W_penalty2, W_penalty3);
    end

    fprintf('=== %d. Nesil Taranan Popülasyon ve Toplam Cezaları ===\n', nesil);
    disp([pop,penaltys]);

    [min_penalty, min_idx] = min(penaltys);
    gen_best(nesil) = min_penalty;
    gen_mean(nesil) = mean(penaltys);
    
    % O anki nesildeki en iyi cezayı bulur. En küçük ceza için çalışır.
    if min_penalty < best_penalty
        best_penalty = min_penalty;
        best_csome   = pop(min_idx, :);
        en_iyi_detay.penalty1 = penalty1(min_idx);
        en_iyi_detay.penalty2 = penalty2(min_idx);
        en_iyi_detay.penalty3 = penalty3(min_idx);
    end
    % Uygunluk fonksiyonu 1 nesil için çalıştı_____________________________
    

    %B) /// TURNUVA SEÇİMİ ///_____________________________________________
    k_turnuva = 2; % Turnuvaya katılacak kromozom sayısı

    % zeros(satır=Popülasyon sayısı, sütun=ders sayısı)
    secilen_ebeveynler = zeros(S_pop, N_courses);
    
    % m, her kromozomun yerini doldurmak için 1'den popülasyondaki kromozom
    % sayısı kadar ilerleyecek
    for m = 1:S_pop

        % Popülasyon içinden k_turnuva kadar rastgele eleman seç.
        % matris=randperm(matris, seçim sayısı)
        adaylar = randperm(S_pop, k_turnuva);
        
        % Seçilen adayların ceza değeri düşük olanını seç.
        % adayların S_pop matrisindeki sırasını alır.
        [~, yerel_idx] = min(penaltys(adaylar));
        
        % Kazanan bireyin satır numarasını bir satır vektörüne aldır.
        kazanan_idx = adaylar(yerel_idx);
        
        % Kazanan kromozomu popülasyondan çekerek seçilen ebeveynlere sırala.
        secilen_ebeveynler(m, :) = pop(kazanan_idx, :);
    end
    % Turnuva seçimi yapıldı_______________________________________________

    %C) /// Tek Noktalı Çaprazlama ///_____________________________________
    new_pop = zeros(S_pop, N_courses); % Elitizm kod bloğu
    new_pop(1, :) = best_csome;
    for t = 2:2:S_pop
        ebeveyn1 = secilen_ebeveynler(t, :);
        if t + 1 <= S_pop
            ebeveyn2 = secilen_ebeveynler(t + 1, :);

        else % Eğer popülasyon tek sayı ise bu çalışır.
            ebeveyn2 = secilen_ebeveynler(1, :);
        end

        if rand() < P_crossover
            % Aralık değerlerinden rastgele biri
            % 9 aralık için 1-9 sayısından herhangi birini seçer.
            kesme = randi([1, N_courses - 1]);

            cocuk1 = [ebeveyn1(1:kesme), ebeveyn2(kesme+1:end)];
            cocuk2 = [ebeveyn2(1:kesme), ebeveyn1(kesme+1:end)];

            % Her zaman periyodunda tam 1 ders olması için çocukları onarma
            %cocuk1 = feasibleF(cocuk1, N_tperiots);
            %cocuk2 = feasibleF(cocuk2, N_tperiots);
        else
            cocuk1 = ebeveyn1;
            cocuk2 = ebeveyn2;
        end

        % Çaprazlama sonucu oluşan yeni neslimiz/popülasyonumuz.
        new_pop(t, :) = cocuk1;
        if t + 1 <= S_pop
            new_pop(t + 1, :) = cocuk2;
        end

    end
    % Tek noktalı çaprazlama sonu__________________________________________
    
    % D) /// Mutasyon (Swap Operatörü) ///_________________________________
    for k = 2:S_pop
        if rand() < P_mutation
            % Rastgele 2 farklı dersin zaman dilimini yer değiştir
            idx = randperm(N_courses, 2);
            gecici = new_pop(k, idx(1));
            new_pop(k, idx(1)) = new_pop(k, idx(2));
            new_pop(k, idx(2)) = gecici;
        end
    end


    % Mutasyonun sonu______________________________________________________
    
    for k = 1:S_pop
        new_pop(k, :) = feasibleF(new_pop(k, :), N_tperiots);
    end
 
    % Bir nesil oluştu ve N_generations kadar devam edecek.
    
    % Mutasyon sonucu oluşan yeni 
    pop = new_pop;

end
% _________________________TUM NESILLERI ARAMA SON_________________________

% En iyi nesli bulma
    for z = 1:S_pop
        [ceza_son, cak_son, ag_son, ard_son] = ...
            fittnesF(pop(z, :), C, W_penalty1, W_penalty2, W_penalty3);
        if ceza_son < best_penalty
            best_penalty           = ceza_son;
            best_csome       = pop(z, :);
            en_iyi_detay.penalty1  = cak_son;
            en_iyi_detay.penalty2 = ag_son;
            en_iyi_detay.penalty3  = ard_son;
        end
    end

%% Sınav Takvimi Genetik Algoritma - 1.6 Nesilleri Tarama

fprintf('=== EN İYİ ÇÖZÜM ÖZETİ (%d Nesil) ===\n', N_generations);
fprintf('En İyi Kromozom      : [%s]\n', num2str(best_csome));
fprintf('Toplam Ceza          : %.2f\n', best_penalty);
fprintf('Zorunlu Çakışma (Sert): %d çift\n', en_iyi_detay.penalty1);
fprintf('Aynı Gün İhlali      : %d çift\n', en_iyi_detay.penalty2);
fprintf('Ardışık Gün İhlali   : %d çift\n\n', en_iyi_detay.penalty3);

% En iyi sınav takvimini 5 Gün x 2 Oturum tablosu olarak göster
gun_isimleri = {'1. Gün'; '2. Gün'; '3. Gün'; '4. Gün'; '5. Gün'};
sabah_sutun  = cell(N_days, 1);
oglen_sutun  = cell(N_days, 1);

for w = 1:N_days
    sabah_dilim = 2*w - 1;
    oglen_dilim = 2*w;

    sabah_dersler = find(best_csome == sabah_dilim);
    oglen_dersler = find(best_csome == oglen_dilim);

    if isempty(sabah_dersler)
        sabah_sutun{w} = '-';
    else
        sabah_sutun{w} = strjoin(arrayfun(@(d) sprintf('D%d', d), sabah_dersler, 'UniformOutput', false), ', ');
    end

    if isempty(oglen_dersler)
        oglen_sutun{w} = '-';
    else
        oglen_sutun{w} = strjoin(arrayfun(@(d) sprintf('D%d', d), oglen_dersler, 'UniformOutput', false), ', ');
    end
end

takvim_tablosu = table(gun_isimleri, sabah_sutun, oglen_sutun, ...
    'VariableNames', {'Gun', 'Sabah_Oturumu', 'Ogleden_Sonra_Oturumu'});
disp(takvim_tablosu);

% Yakınsama Grafiği Gösterimi______________________________________________
figure;

plot(1:nesil, gen_best, '-o', 'LineWidth', 1.5); hold on;
plot(1:nesil, gen_mean, '--s', 'LineWidth', 1.2);
xlabel('Nesil Sayısı'); ylabel('Toplam Ceza Değeri');
title('Genetik Algoritma Ceza Eğrisi');
legend('Nesildeki En İyi Ceza', 'Popülasyonun Ortalaması', 'Location', 'best');
grid on;
%__________________________________________________________________________


%% Sınav Takvimi G A - UYGUNLUK FONKSİYONU
    function [N_penaltys, N_overlaps, N_samedays, N_nextdays]= ...
    fittnesF(kromozom, C, W_penalty1, W_penalty2, W_penalty3)

    % length en büyük boyutunun uzunluğu, sütun sayısı
    n = length(kromozom);

    % gün sayısı, ceil kesirli ifadeyi üst değerine yuvarlar
    % kromozomdaki zaman periyotlarını gün kromozomuna çevirir
    % gunler zaman per=[1,2,3,4,5,6,7,8,9,10]->gun=[1,1,2,2,3,3,4,4,5,5]
    % gunler zaman per=[10,1,9,2,8,3,7,4,6,5]->gun=[5,1,5,1,4,2,4,2,3,3]
    gunler = ceil(kromozom / 2); 

    N_overlaps = 0;
    N_samedays = 0;
    N_nextdays  = 0;
    
    % C simetrik olduğu için alt üçgen matrisi taraması için döngü
    % numaraları böyle atanmalı.
    for i = 1:n-1 %satır numarası
        for j = i+1:n %sütun numarası
            if C(i, j) == 1 % C matrisi i.satır j.sütun, i.ders vs j.ders

                % C(1,4)==1 D1-D4 çakışıyorsa [5 _ _ 5 _ _ _ _ _ _]
                if kromozom(i) == kromozom(j)
                    % Zorunlu kısıt ihlali: Aynı gün ve aynı oturum
                    N_overlaps = N_overlaps + 1;
                
                % C(1,4)==1 D1-D4 çakışıyorsa
                % krmzm=[5 _ _ 6 _ _ _ _ _ _] -> gun=[3 _ _ 3 _ _ _ _ _ _]
                elseif gunler(i) == gunler(j)
                    % Yayma ihlali: Aynı gün farklı oturum
                    N_samedays = N_samedays + 1;

                % C(1,4)==1 D1-D4 çakışıyorsa
                % krmzm=[4 _ _ 6 _ _ _ _ _ _] -> gun=[2 _ _ 3 _ _ _ _ _ _]
                % |2-3|=1 peş peşe günlere geldiler
                % abs, absulute value mutlak değer fonksiyonu
                elseif abs(gunler(i) - gunler(j)) == 1
                    % Yayma ihlali: Ardışık günler
                    N_nextdays = N_nextdays + 1;
                
                end %çakışma cezası
            end %C(i,j)==1 kontrolü
        end %sütun kontrolü
    end %satır konrolü

    % Cezaların toplamı
    N_penaltys=(W_penalty1*N_overlaps)...
             +(W_penalty2*N_samedays)...
             +(W_penalty3*N_nextdays);

    
    end

%% Sınav Takvimi G A - OLURLULUK FONKSİYONU
    function sample_chromosome = feasibleF(sample_chromosome, Tperiyot)

    % [1,2,3,4,5,6,7,8,9,10] matrisine özgü olan sayıları bul
    % 1.matriste olup 2.matriste olmayan sayıları satır vektörü şeklinde
    % döndürür.
    % Yani 2 sayısı sample_choromosome'da yoksa 2 yi döndürür. Pazartesi
    % öğleden sonra ders olmadığı anlamına gelir.
    row_emptydays = setdiff(1:Tperiyot, sample_chromosome);
    
    % Eğer boşgün yoksa yani row_emptydays=[] ise fonksiyon biter.
    if isempty(row_emptydays)
        return;
    end

    % Boş günlerin numaralarını kendi arasında karıştır.
    row_emptydays = row_emptydays(randperm(length(row_emptydays)));

    tarama = false(1, Tperiyot);
    eksik_idx  = 1;

    for i = 1:length(sample_chromosome)
        if tarama(sample_chromosome(i))
            sample_chromosome(i) = row_emptydays(eksik_idx);
            eksik_idx = eksik_idx + 1;
        else
            tarama(sample_chromosome(i)) = true;
        end
    end
    end