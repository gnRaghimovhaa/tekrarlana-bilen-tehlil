# Reproducibility Report

## 1. Layihənin məqsədi

Bu layihənin məqsədi internship müraciət datası üzərində aparılan data analiz prosesinin başqa analitiklər tərəfindən eyni nəticələrlə yenidən icra edilə bilməsini təmin etməkdir.

Layihədə data cleaning və data validation prosesləri hazırlanmış, analiz axını sənədləşdirilmişdir.

---

## 2. İstifadə olunan mühit

Layihə aşağıdakı alətlərdən istifadə edilərək hazırlanmışdır:

- Python
- Jupyter Notebook
- Visual Studio
- Matplotlib
- GitHub

Python kitabxanaları `requirements.txt` faylında qeyd edilmişdir.

---

## 3. Təkrar icra prosesi

Layihənin yenidən işlədilməsi üçün aşağıdakı addımlar tətbiq edilmişdir:

### Addım 1

Repository lokal mühitə klonlanmışdır.

### Addım 2

Lazımi kitabxanalar quraşdırılmışdır:

```bash
pip install -r requirements.txt
```

### Addım 3

Data cleaning prosesi icra edilmişdir:

```bash
python scripts/clean.py
```

Nəticədə:

```
data/clean.csv
```

faylı uğurla yaradılmışdır.

### Addım 4

Data validation prosesi icra edilmişdir:

```bash
python scripts/validation.py
```

Dataset aşağıdakı keyfiyyət yoxlamalarından keçirilmişdir.

---

## 4. Yoxlanılan nəticələr

Təkrar icra zamanı aşağıdakı yoxlamalar aparılmışdır:

| Yoxlama | Nəticə |
|---|---|
| Dataset sütunlarının mövcudluğu | PASSED |
| Duplicate məlumatların yoxlanılması | PASSED |
| Missing values yoxlanılması | PASSED |
| Status dəyərlərinin yoxlanılması | PASSED |
| Score aralığının yoxlanılması | PASSED |

---

## 5. Test nəticəsi

Layihə lokal mühitdə sıfırdan işə salınaraq test edilmişdir.

Test zamanı:

- `clean.py` skripti uğurla icra edilmişdir.
- `clean.csv` faylı yaradılmışdır.
- `validation.py` skripti dataset üzərində bütün yoxlamaları uğurla keçmişdir.

Test nəticəsinin sübutu:

```
screenshots/test_result.png
```

faylında saxlanılmışdır.

---

## 6. Məhdudiyyətlər

Layihədə istifadə olunan dataset sintetik məlumatlardan hazırlanmışdır.

Məhdudiyyətlər:

- Real istifadəçi məlumatlarını əks etdirmir.
- Böyük həcmli real sistemlər üçün əlavə optimizasiya tələb oluna bilər.
- Real layihələrdə əlavə data governance və təhlükəsizlik qaydaları tətbiq edilməlidir.

---

## 7. Gələcək təkmilləşdirmələr

Gələcəkdə aşağıdakı inkişaflar edilə bilər:

1. Avtomatik unit testlərin əlavə edilməsi.
2. CI/CD pipeline qurulması.
3. Daha çox data keyfiyyəti qaydalarının tətbiqi.
4. Böyük datasetlər üzərində performans testlərinin aparılması.

---

## 8. Nəticə

Bu layihə data analiz prosesinin yalnız son nəticəsini deyil, həmin nəticənin əldə edilmə mərhələlərini də sənədləşdirir.

Hazırlanan struktur başqa analitiklərin eyni addımları izləyərək layihəni yenidən işlətməsinə imkan verir.
