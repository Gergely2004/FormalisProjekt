# Használati Példák

Ez a dokumentum részletes példákat mutat be a nyelv különböző módokon történő használatára.

## 1. Parser Mód - Fájl Futtatása

A legegyszerűbb használati mód: írj egy `.txt` fájlt és futtasd a parser-rel.

### Példa:

**Fájl létrehozása (`my_program.txt`):**
```javascript
// Egyszerű számítás
x = 5;
y = 10;
result = x * y + 20;
```

**Futtatás:**
```bash
.venv\Scripts\python.exe parser.py my_program.txt
```

**Kimenet:**
```
Fájl parsázása: my_program.txt
------------------------------------------------------------
✓ Parsázás sikeres!

Szintaxisfa:
[...]

Program végrehajtása:
------------------------------------------------------------

Végső változók:
  result = 70.0
  x = 5.0
  y = 10.0
```

---

## 2. Interaktív REPL Mód

Ideális gyors teszteléshez és kísérletezéshez.

### Indítás:

```bash
.venv\Scripts\python.exe repl.py
```

### Használati Példák:

#### A) Egyszerű Számítások

```
>>> x = 10;
✓ Végrehajtva
>>> y = 20;
✓ Végrehajtva
>>> sum = x + y;
✓ Végrehajtva
>>> .vars
Aktuális változók:
  sum = 30.0
  x = 10.0
  y = 20.0
```

#### B) Függvények Definiálása

```
>>> function add(a, b) {
...     return a + b;
... }
✓ Végrehajtva
>>> result = add(15, 25);
✓ Végrehajtva
>>> .vars
Aktuális változók:
  result = 40.0
```

#### C) While Ciklus

```
>>> i = 0;
✓ Végrehajtva
>>> sum = 0;
✓ Végrehajtva
>>> while (i < 5) {
...     sum = sum + i;
...     i = i + 1;
... }
✓ Végrehajtva
>>> .vars
Aktuális változók:
  i = 5.0
  sum = 10.0
```

#### D) Környezet Kezelés

```
>>> .vars          # Változók listázása
>>> .funcs         # Függvények listázása
>>> .clear         # Minden törlése
>>> .exit          # Kilépés
```

---

## 3. Python API - Beágyazott Használat

Használd a nyelvet Python programjaidban.

### Példa 1: Alapvető Használat

```python
from language_api import LanguageAPI

# API létrehozása
api = LanguageAPI()

# Kód végrehajtása
code = """
    x = 10;
    y = 20;
    result = x + y;
"""

result = api.execute(code)

if result['success']:
    print("Sikeres végrehajtás!")
    print("Változók:", result['variables'])
    # Kimenet: Változók: {'x': 10.0, 'y': 20.0, 'result': 30.0}
else:
    print("Hiba:", result['error'])
```

### Példa 2: Változók Kezelése Python Oldalról

```python
from language_api import LanguageAPI

api = LanguageAPI()

# Változó beállítása Python-ból
api.set_variable('x', 100)
api.set_variable('y', 200)

# Kód végrehajtása a beállított változókkal
api.execute("sum = x + y;")

# Változó lekérése Python-ba
sum_value = api.get_variable('sum')
print(f"Az összeg: {sum_value}")  # Az összeg: 300.0
```

### Példa 3: Függvények Használata

```python
from language_api import LanguageAPI

api = LanguageAPI()

# Függvény definiálása
api.execute("""
    function calculate(a, b) {
        temp = a * 2;
        result = temp + b;
        return result;
    }
""")

# Függvény hívása
api.execute("output = calculate(10, 5);")

# Eredmény lekérése
output = api.get_variable('output')
print(f"Eredmény: {output}")  # Eredmény: 25.0

# Függvények listázása
functions = api.get_all_functions()
print("Függvények:", functions)
# Függvények: {'calculate': {'params': ['a', 'b']}}
```

### Példa 4: Fájl Végrehajtása

```python
from language_api import LanguageAPI

api = LanguageAPI()

# Fájl betöltése és végrehajtása
result = api.execute_file('examples/example4.txt')

if result['success']:
    print("Fájl sikeresen végrehajtva!")
    print("Változók:", result['variables'])
    print("Függvények:", result['functions'])
```

### Példa 5: Hibakezelés

```python
from language_api import LanguageAPI

api = LanguageAPI()

# Szándékos hiba
result = api.execute("x = y + 10;")  # y nincs definiálva

if not result['success']:
    print("Hiba történt:", result['error'])
    # Kimenet: Hiba történt: Futási hiba: Változó 'y' nem definiált
```

### Példa 6: Állapot Kezelés

```python
from language_api import LanguageAPI

api = LanguageAPI()

# Első futtatás
api.execute("x = 10;")
print("x =", api.get_variable('x'))  # 10.0

# Második futtatás - x megmarad
api.execute("x = x + 5;")
print("x =", api.get_variable('x'))  # 15.0

# Állapot törlése
api.clear()
print("x =", api.get_variable('x'))  # None
```

---

## 4. Gyakorlati Alkalmazási Példák

### Példa 1: Konfiguráció Betöltő

```python
from language_api import LanguageAPI

def load_config(config_file):
    """Konfiguráció betöltése a nyelvvel írva"""
    api = LanguageAPI()
    result = api.execute_file(config_file)
    
    if result['success']:
        return result['variables']
    else:
        raise Exception(f"Konfigurációs hiba: {result['error']}")

# config.txt:
# timeout = 30;
# max_retries = 3;
# buffer_size = 1024;

config = load_config('config.txt')
print(f"Timeout: {config['timeout']}")
print(f"Max retries: {config['max_retries']}")
```

### Példa 2: Matematikai Kifejezés Kiértékelő

```python
from language_api import LanguageAPI

def evaluate_expression(expression, variables=None):
    """Matematikai kifejezés kiértékelése"""
    api = LanguageAPI()
    
    # Változók beállítása
    if variables:
        for name, value in variables.items():
            api.set_variable(name, value)
    
    # Kifejezés végrehajtása
    code = f"result = {expression};"
    result = api.execute(code)
    
    if result['success']:
        return api.get_variable('result')
    else:
        raise ValueError(result['error'])

# Használat
result = evaluate_expression("2 * x + y", {'x': 10, 'y': 5})
print(f"Eredmény: {result}")  # 25.0
```

### Példa 3: Egyszerű Sablon Rendszer

```python
from language_api import LanguageAPI

def process_template(template_file, parameters):
    """Sablon feldolgozása paraméterekkel"""
    api = LanguageAPI()
    
    # Paraméterek beállítása
    for name, value in parameters.items():
        api.set_variable(name, value)
    
    # Sablon végrehajtása
    result = api.execute_file(template_file)
    
    if result['success']:
        return result['variables']
    else:
        raise Exception(result['error'])

# template.txt:
# width = 800;
# height = 600;
# area = width * height;
# aspect_ratio = width / height;

result = process_template('template.txt', {})
print(f"Területe: {result['area']}")
print(f"Képarány: {result['aspect_ratio']}")
```

---

## 5. REPL Parancsok Referencia

| Parancs | Leírás | Példa |
|---------|--------|-------|
| `.help` | Súgó megjelenítése | `.help` |
| `.vars` | Változók listázása | `.vars` |
| `.funcs` | Függvények listázása | `.funcs` |
| `.clear` | Környezet törlése | `.clear` |
| `.code` | Beírt kód megjelenítése | `.code` |
| `.run` | Kód újrafuttatása | `.run` |
| `.exit` | Kilépés | `.exit` |

---

## 6. Tippek és Trükkök

### Tip 1: Többsoros Kód a REPL-ben

```
>>> function factorial(n) {
...     if (n <= 1) {
...         return 1;
...     }
...     result = 1;
...     i = 1;
...     while (i <= n) {
...         result = result * i;
...         i = i + 1;
...     }
...     return result;
... }
✓ Végrehajtva
```

### Tip 2: Gyors Debug Python API-val

```python
api = LanguageAPI()
api.execute(your_code)

# Összes változó kiírása
print("Változók:", api.get_all_variables())

# Specifikus változó ellenőrzése
print("x értéke:", api.get_variable('x'))
```

### Tip 3: Hibakezelés Wrapping

```python
def safe_execute(api, code):
    """Biztonságos végrehajtás hibaüzenettel"""
    result = api.execute(code)
    if not result['success']:
        print(f"❌ Hiba: {result['error']}")
        return None
    return result['variables']
```

---

## Összefoglalás

Három fő módszer áll rendelkezésre:

1. **Parser mód**: Teljes programok futtatása fájlból
2. **REPL mód**: Interaktív kísérletezés
3. **Python API**: Beágyazás Python programokba

Válaszd azt, amelyik a legjobban illeszkedik a használati esetedhez!
