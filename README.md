# mystery_module

`mystery_module.py` küçük bir yardımcı modüldür ve şu an için bir tek fonksiyon içerir:

- `fn_x(a, b, c)`: ikinci dereceden bir denklemin köklerini hesaplar (a*x^2 + b*x + c = 0).

## Fonksiyon detayları

### `fn_x(a, b, c)`
- `a` (float/int): Katsayı a (sıfırdan farklı olmalı).
- `b` (float/int): Katsayı b.
- `c` (float/int): Katsayı c.

Dönüş:
- Kökler real ise `(x1, x2)` tuple'ı.
- Diskriminant (`b^2 - 4ac`) negatifse `None` (gerçek kök yok).

## Kullanım örneği

```python
from mystery_module import fn_x

result = fn_x(1, -3, 2)  # x^2 - 3x + 2 = 0 => kökler 1 ve 2
if result is None:
    print("Gerçek kök yok")
else:
    x1, x2 = result
    print(f"Kökler: {x1}, {x2}")
```

## Güvenlik ve sınırlamalar

- `a` = 0 durumunda (lineer denklem) bug olmaz ama `2*a` sıfır olur; `a` için pozitif/negatif değer kullanın.
- Karmaşık kökler hesaplanmıyor, negatif diskriminant `None` döner.

## Geliştirme önerisi

- `a=0` için özel durum ekle (lineer denklem)
- karmaşık sayı desteği (complex kökler) ekleme
- hata kontrolü için `TypeError`/`ValueError` raise etme
