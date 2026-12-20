# Reproducible Data Analysis Project

## Layihənin məqsədi

Bu layihənin məqsədi data analiz prosesini başqa analitikin eyni nəticəni əldə edə biləcəyi şəkildə paketləmək və sənədləşdirməkdir.

Layihədə sintetik internship müraciət datası istifadə olunaraq:

- məlumatların təmizlənməsi
- data keyfiyyətinin yoxlanılması
- nəticələrin təkrar yaradılması prosesi hazırlanmışdır

Məqsəd odur ki, başqa istifadəçi repository-ni yüklədikdən sonra lazımi kitabxanaları quraşdıraraq eyni nəticələri əldə edə bilsin.

---

# Layihə strukturu

```text
task-10/
│
├── data/
│   ├── raw.csv
│   └── clean.csv
│
├── scripts/
│   ├── clean.py
│   └── validation.py
│
├── reports/
│   └── reproducibility_report.md
│
├── screenshots/
│   └── test_result.png
│
├── requirements.txt
│
└── README.md
```

---

# İstifadə olunan alətlər

- Python
- Pandas
- NumPy
- Matplotlib
- GitHub

Dataset sintetik məlumatlardan hazırlanmışdır və şəxsi məlumat istifadə olunmamışdır.

---

# Quraşdırma

Repository-ni yüklədikdən sonra lazımi kitabxanaları quraşdırın:

```bash
pip install -r requirements.txt
```

---

# İcra addımları

## 1. Data Cleaning

Raw dataset təmizlənir və yeni dataset yaradılır.

```bash
python scripts/clean.py
```

Nəticədə:

```
data/clean.csv
```

faylı yaradılır.

---

## 2. Data Validation

Təmizlənmiş dataset yoxlanılır.

```bash
python scripts/validation.py
```

Yoxlanılan hissələr:

- sütunların mövcudluğu
- boş dəyərlər
- duplicate məlumatlar
- status dəyərləri
- score aralığı

---

# Analiz axını

```
raw.csv

    ↓

clean.py

    ↓

clean.csv

    ↓

validation.py

    ↓

Validation nəticələri
```

---

# Dataset haqqında

| Column | Description |
|---|---|
| application_id | Müraciət identifikatoru |
| created_at | Müraciət tarixi |
| status | Müraciət statusu |
| score | Qiymətləndirmə balı |

---

# Təkrar icra testi

Layihə başqa mühitdə aşağıdakı addımlarla yenidən işlədilə bilər:

1. Repository klonlanır.
2. Requirements quraşdırılır.
3. Cleaning skripti işlədilir.
4. Validation skripti işlədilir.
5. Eyni nəticələrin alındığı yoxlanılır.

---

# Test nəticələri

Layihə lokal mühitdə test edilmişdir.

İcra olunan əmrlər:

```bash
python scripts/clean.py

python scripts/validation.py
```

Nəticələr:

- Clean dataset uğurla yaradılmışdır.
- Dataset validation yoxlamalarından uğurla keçmişdir.

Validation nəticələri:

- Column validation: PASSED
- Duplicate check: PASSED
- Missing value check: PASSED
- Status validation: PASSED
- Score validation: PASSED

Test sübutu:

```
screenshots/test_result.png
```

---

# Məhdudiyyətlər

- Dataset real istifadəçi məlumatlarını əks etdirmir.
- Məlumatlar sintetik şəkildə yaradılmışdır.
- Real sistemlərdə əlavə təhlükəsizlik və data governance yoxlamaları tələb oluna bilər.

---

# Gələcək təkmilləşdirmələr

1. Avtomatik testlərin əlavə edilməsi.
2. Daha çox data keyfiyyəti qaydalarının yaradılması.
3. CI/CD pipeline qurulması.
4. Daha böyük datasetlər üzərində test aparılması.

---

# Nəticə

Bu layihə data analiz prosesinin yalnız nəticəsini deyil, həmin nəticənin necə əldə edildiyini də sənədləşdirir.

Hazırlanan struktur analiz prosesinin başqa analitiklər tərəfindən təkrar icra edilməsinə imkan verir.