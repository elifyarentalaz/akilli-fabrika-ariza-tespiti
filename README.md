# Akıllı Fabrika: Arıza Tespiti ve Makine Segmentasyonu

BIL 307 Yapay Öğrenmenin Temelleri dersi hackathon projesi (Sakarya Uygulamalı Bilimler Üniversitesi, Aralık 2026).

Grup üyeleri: Arda Mutluşahinoğlu, Elif Yaren Talaz, Kübra Kurban

## Problem

AdaFab adlı kurgusal bir fabrikada pres, CNC, kompresör ve konveyör makineleri çalışıyor. Her makinede sıcaklık, titreşim, basınç, devir, akım, nem ve gürültü sensörleri var. Projede üç iş yaptık:

1. **Arıza tahmini:** `train.csv` (3000 kayıt) ile model eğitip `test.csv`'deki 1000 kayıt için arıza tahmini yaptık. Arıza oranı %12,7 olduğu için başarıyı arıza sınıfının F1 skoruyla ölçtük.
2. **Makine segmentasyonu:** Tipi bilinmeyen 800 makineyi (`kumeleme.csv`) sensör değerlerine göre kümeledik.
3. **PCA:** Sensörlerin ne kadar tekrar eden bilgi taşıdığını inceledik.

## Sonuçlar

| | |
|---|---|
| Seçilen model | HistGradientBoosting + Random Forest (soft voting), karar eşiği 0,59 |
| Doğrulama | 5-katlı stratified CV, 3 tekrar |
| Arıza F1 (CV) | 0,828 (nested CV: 0,816 ± 0,04) |
| Kümeleme | GMM, k = 4 (BIC ile seçildi), 5 sensör |
| PCA | PC1 varyansın %56,7'si; %90 varyans için 4 bileşen |

Denenen diğer modeller (F1): Lojistik Regresyon 0,703 · kNN 0,601 · Naive Bayes 0,654 · SVM 0,704 · Random Forest 0,806 · HistGradientBoosting 0,826

Önemli kararlar:

- `teknisyen_cagrildi` sütunu çıkarıldı: arızadan sonra oluşan bir bilgi (veri sızıntısı).
- `-999` değerleri sensör hata kodu, %100'ün üstündeki nem değerleri hatalı kayıt kabul edildi; ikisi de medyanla dolduruldu.
- Kümelemeden bulunan makine tipine göre her sensörün "tipine göre sapması" özellik olarak eklendi. En önemli 3 özellikten ikisi bu özellikler.

### Bu kararların etkisi

| Deneme | Arıza F1 (CV) |
|---|---|
| Seçilen model | 0,828 |
| Kümelemeden gelen özellikler olmadan | 0,793 |
| `teknisyen_cagrildi` eklenseydi (yalnızca karşılaştırma, HistGradientBoosting ile) | 0,928 |

Son satırdaki artış gerçek değil: bu sütunun tahminlerimizle korelasyonu train'de 0,706 iken test'te -0,021. Yani sütuna güvenen bir model test verisinde büyük ihtimalle kötü sonuç verirdi.

Ayrıntılar ve gerekçeler `notebook.ipynb` içinde.

Teslim dosyalarının tutarlılığı ek paket kurmadan kontrol edilebilir:

```bash
python3 -m unittest discover tests
```

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `notebook.ipynb` | Tüm çalışma (veri hazırlığı, sınıflandırma, kümeleme, PCA) |
| `train.csv`, `test.csv`, `kumeleme.csv` | Ders kapsamında verilen veri setleri |
| `tahmin_ariza.csv` | test.csv için arıza tahminleri |
| `tahmin_kume.csv` | kumeleme.csv için küme numaraları |
| `ozet.json` | Denenen modeller, skorlar ve gerekçeler |

## Çalıştırma

Python 3.12 veya üstü gerekir; `requirements.txt` içindeki sürümler daha eski Python'larda kurulmaz.

```bash
python3 --version          # 3.12+ olmalı
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebook.ipynb
```

Notebook baştan sona yaklaşık 3 dakikada çalışıyor ve `tahmin_ariza.csv`, `tahmin_kume.csv` ve `ozet.json` dosyalarını yeniden üretiyor.

## Yapay zekâ kullanımı

Kod yazma, hata ayıklama ve analiz fikirleri için Claude (Anthropic) kullanıldı. Bu kullanım `ozet.json` içinde de beyan edilmiştir.
