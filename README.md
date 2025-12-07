# Fordítóprogramok - Nyelvi Komplexitás Projekt
---

A projekt bemutatja a következő fordítóprogramozási koncepciókat:
- Lexikális analízis és tokenizálás
- Szintaktikus analízis (parsing) EBNF nyelvtan alapján
- Absztrakt szintaxisfa (AST) felépítése
- Szemantikai analízis és interpreter implementáció
- Változók, függvények, vezérlési szerkezetek kezelése

## Funkciók

A nyelv a következő funkciókat támogatja:

### 1. Változók és Értékadás
- Változók definiálása és értékadás
- Dinamikus típusok (számok)

### 2. Aritmetikai Műveletek
- Alapműveletek: `+`, `-`, `*`, `/`, `%`
- Unáris műveletek: `-` (negálás)
- Kifejezések kiértékelése operátor precedencia szerint

### 3. Összehasonlító Műveletek
- `==` (egyenlő)
- `!=` (nem egyenlő)
- `<`, `>`, `<=`, `>=`

### 4. Vezérlési Szerkezetek
- **If-else** utasítás: feltételes elágazás
- **While** ciklus: iteráció feltétel alapján

### 5. Függvények
- Függvények definiálása paraméterekkel
- Függvényhívás argumentumokkal
- Return utasítás visszatérési értékkel

### 6. Kommentek
- Egysoros komment: `// komment`
- Többsoros komment: `/* komment */`

## Technológia

- **Parser**: Lark (Python parsing library)
- **Nyelvtan**: EBNF formátumú definíció
- **Implementáció**: Python 3.12

## Telepítés

1. Python virtuális környezet már konfigurálva van a `.venv` könyvtárban
2. A szükséges csomagok telepítése (ha még nem történt meg):
```bash
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Használat

### 1. Fájl futtatása (Parser mód)

A parser futtatása egy forrásfájllal:

```bash
.venv\Scripts\python.exe parser.py examples\example1.txt
```

Vagy PowerShell-ben:

```powershell
& ".venv\Scripts\python.exe" parser.py examples\example1.txt
```

### 2. Interaktív REPL mód

Interaktív parancssorból közvetlenül írhatsz kódot:

```bash
.venv\Scripts\python.exe repl.py
```

Példa használat:
```
>>> x = 10;
✓ Végrehajtva
>>> y = 20;
✓ Végrehajtva
>>> z = x + y;
✓ Végrehajtva
>>> .vars
Aktuális változók:
  x = 10.0
  y = 20.0
  z = 30.0
```

**REPL parancsok:**
- `.help` - Segítség
- `.vars` - Változók listázása
- `.funcs` - Függvények listázása
- `.clear` - Környezet törlése
- `.exit` - Kilépés

### 3. Python API használat

Használd a nyelvet közvetlenül Python programból:

```python
from language_api import LanguageAPI

# API létrehozása
api = LanguageAPI()

# Kód végrehajtása
result = api.execute("""
    x = 10;
    y = 20;
    sum = x + y;
""")

# Változó lekérése
print(api.get_variable('sum'))  # 30.0

# Változó beállítása Python oldalról
api.set_variable('z', 100)

# Fájl végrehajtása
result = api.execute_file('examples/example1.txt')
```

Példa program:
```bash
.venv\Scripts\python.exe language_api.py
```

### Összes példa futtatása

Windows batch script segítségével:

```bash
run_all_examples.bat
```

### Automatikus tesztelés

Python teszt script, amely ellenőrzi az összes példa helyes futását:

```bash
.venv\Scripts\python.exe test.py
```

## Projekt Struktúra

```
.
├── .gitignore               # Git figyelmen kívül hagyandó fájlok
├── grammar.lark             # Lark nyelvtan definíció (EBNF)
├── parser.py                # Parser és interpreter implementáció
├── repl.py                  # Interaktív REPL (Read-Eval-Print Loop)
├── language_api.py          # Python API a nyelv használatához
├── test.py                  # Automatikus teszt script
├── requirements.txt         # Python függőségek
├── run_all_examples.bat     # Batch script az összes példa futtatásához
├── README.md                # Projekt dokumentáció (ez a fájl)
├── USAGE_EXAMPLES.md        # Részletes használati példák
├── LANGUAGE_REFERENCE.md    # Részletes nyelvtan referencia
└── examples/                # Példa programok
    ├── example1.txt         # Aritmetikai műveletek
    ├── example2.txt         # If-else vezérlés
    ├── example3.txt         # While ciklus (faktoriális)
    ├── example4.txt         # Függvények
    └── example5.txt         # Komplex példa (Fibonacci)
```

## Dokumentáció

- **README.md**: Projekt áttekintés és gyors útmutató
- **USAGE_EXAMPLES.md**: Részletes használati példák mind a három módhoz
- **LANGUAGE_REFERENCE.md**: Részletes nyelvtan leírás, szintaxis és szemantika
- **grammar.lark**: Formális nyelvtan EBNF formátumban

## Példák

### Példa 1: Egyszerű aritmetika
```
x = 10;
y = 20;
z = x + y * 2;  // z = 50
```

### Példa 2: Vezérlési szerkezet
```
x = 15;
if (x > 10) {
    y = 1;
} else {
    y = 2;
}
```

### Példa 3: Függvények
```
function add(a, b) {
    return a + b;
}

result = add(5, 3);  // result = 8
```

### Példa 4: Faktoriális számítás while ciklussal
```
n = 5;
fact = 1;
i = 1;

while (i <= n) {
    fact = fact * i;
    i = i + 1;
}
// fact = 120
```

## Nyelvtan Szabályok

A teljes nyelvtan definíció a `grammar.lark` fájlban található. Főbb szabályok:

- **Program**: utasítások sorozata
- **Utasítások**: értékadás, függvénydeklaráció, függvényhívás, vezérlési szerkezetek
- **Kifejezések**: aritmetikai és logikai kifejezések precedencia szabályokkal
- **Terminálok**: számok, azonosítók, operátorok

## Interpreter Működése

1. **Parsázás**: A forráskód szintaxisfává alakítása Lark segítségével
2. **AST Transzformáció**: A szintaxisfa bejárása és értelmezése
3. **Végrehajtás**: 
   - Változók tárolása szótárban
   - Függvények tárolása név szerint
   - Utasítások szekvenciális végrehajtása
   - Kifejezések kiértékelése

## Hibakezelés

- Szintaxis hibák detektálása parsázáskor
- Futási hibák kezelése:
  - Definiálatlan változók
  - Definiálatlan függvények
  - Nullával való osztás
  - Végtelen ciklusok (max 10000 iteráció)
  - Paraméter szám ellenőrzés

## Futtatási Példa

```bash
> .venv\Scripts\python.exe parser.py examples/example5.txt

Fájl parsázása: examples/example5.txt
------------------------------------------------------------
✓ Parsázás sikeres!

Szintaxisfa:
[szintaxisfa kiírása]
------------------------------------------------------------

Program végrehajtása:
------------------------------------------------------------

Végső változók:
  a = 34.0
  b = 55.0
  fib10 = 55.0
  fib5 = 5.0
  i = 11.0
  result = 60.0
  temp = 55.0

Definiált függvények:
  fib(n)
```