# Nyelvtan Referencia

Ez a dokumentum részletesen leírja a megvalósított programozási nyelv nyelvtanát és szemantikáját.

## EBNF Nyelvtan

A teljes nyelvtan a `grammar.lark` fájlban található. Az alábbiakban a főbb nyelvi konstrukciók részletes leírása következik.

## Nyelvi Elemek

### 1. Program Struktúra

```ebnf
program ::= statement+
```

A program utasítások sorozata. Minden utasítás sorrendben kerül végrehajtásra.

### 2. Utasítások

```ebnf
statement ::= assignment
           | function_def
           | function_call
           | if_statement
           | while_statement
           | return_statement
           | expression
```

#### 2.1 Értékadás (Assignment)

```ebnf
assignment ::= NAME "=" expression ";"
```

**Példa:**
```
x = 10;
y = x + 5;
result = calculate(x, y);
```

**Szemantika:**
- Létrehoz egy új változót vagy frissíti egy meglévő változó értékét
- A kifejezés jobbról balra értékelődik ki
- Nincs típusdeklaráció, dinamikus típuskezelés

#### 2.2 Függvény Definíció

```ebnf
function_def ::= "function" NAME "(" parameter_list? ")" "{" statement* "}"
parameter_list ::= NAME ("," NAME)*
```

**Példa:**
```
function add(a, b) {
    return a + b;
}

function factorial(n) {
    if (n <= 1) {
        return 1;
    }
    result = 1;
    i = 1;
    while (i <= n) {
        result = result * i;
        i = i + 1;
    }
    return result;
}
```

**Szemantika:**
- A függvények első osztályú objektumok
- Lokális scope: a paraméterek lokális változók
- Return nélkül a függvény 0.0-t ad vissza
- Lehet 0 vagy több paraméter

#### 2.3 Függvényhívás

```ebnf
function_call ::= NAME "(" argument_list? ")" ";"
argument_list ::= expression ("," expression)*
```

**Példa:**
```
print_result(42);
calculate(x, y, z);
```

**Szemantika:**
- Az argumentumok balról jobbra értékelődnek ki
- A paraméterek száma és az argumentumok száma meg kell egyezzen
- Érték szerinti paraméterátadás

#### 2.4 If-Else Utasítás

```ebnf
if_statement ::= "if" "(" expression ")" "{" statement* "}" else_block?
else_block ::= "else" "{" statement* "}"
```

**Példa:**
```
if (x > 10) {
    y = 1;
} else {
    y = 2;
}

if (condition) {
    do_something();
}
```

**Szemantika:**
- A feltétel kifejezés 0 értéke hamis, minden más érték igaz
- Az else ág opcionális
- Csak az egyik blokk hajtódik végre

#### 2.5 While Ciklus

```ebnf
while_statement ::= "while" "(" expression ")" "{" statement* "}"
```

**Példa:**
```
i = 0;
while (i < 10) {
    sum = sum + i;
    i = i + 1;
}
```

**Szemantika:**
- A feltétel minden iteráció előtt kiértékelődik
- 0 hamis, minden más érték igaz
- Maximum 10000 iteráció végtelen ciklus elleni védelem

#### 2.6 Return Utasítás

```ebnf
return_statement ::= "return" expression? ";"
```

**Példa:**
```
return x + y;
return;
```

**Szemantika:**
- Kilép a függvényből és visszaad egy értéket
- Kifejezés nélkül 0.0-t ad vissza
- Csak függvényen belül használható

### 3. Kifejezések

A kifejezések operátor precedencia szerint értékelődnek ki:

#### Precedencia Sorrend (magasabbtól alacsonyabbig):

1. **Elsődleges** (Primary)
   - Literálok (számok)
   - Változók
   - Zárójelezett kifejezések
   - Függvényhívások

2. **Unáris Operátorok**
   ```
   - (negálás)
   ! (logikai negáció)
   ```

3. **Multiplikatív Operátorok**
   ```
   * (szorzás)
   / (osztás)
   % (maradék)
   ```

4. **Additív Operátorok**
   ```
   + (összeadás)
   - (kivonás)
   ```

5. **Összehasonlító Operátorok**
   ```
   == (egyenlő)
   != (nem egyenlő)
   < (kisebb)
   > (nagyobb)
   <= (kisebb vagy egyenlő)
   >= (nagyobb vagy egyenlő)
   ```

#### Példák kifejezésekre:

```
2 + 3 * 4           // 14 (nem 20)
(2 + 3) * 4         // 20
x < 10 == y > 5     // Összehasonlítás eredményének összehasonlítása
-x + y              // Unáris mínusz precedenciája magasabb
```

### 4. Típusok

A nyelv dinamikusan típusos, de jelenleg csak egy típust támogat:

- **Number**: Lebegőpontos számok (float)
  - Literálok: `42`, `3.14`, `-10`, `0.5`
  - Boolean értékek számként: `0.0` (hamis), nem-nulla (igaz)

### 5. Változók és Scope

**Scope szabályok:**
- Globális scope: a főprogramban definiált változók
- Lokális scope: függvény paraméterek és függvényen belül definiált változók
- Lokális változók elfedik a globális változókat

**Példa:**
```
x = 10;  // Globális

function test(x) {  // x paraméter elfedi a globális x-et
    y = x + 5;      // y lokális
    return y;
}

result = test(20);  // x továbbra is 10 a globális scope-ban
```

### 6. Kommentek

```ebnf
COMMENT ::= "//" [^\n]*
BLOCK_COMMENT ::= "/*" (.|\n)*? "*/"
```

**Példák:**
```
// Ez egy egysoros komment

/* Ez egy 
   többsoros 
   komment */

x = 42;  // Inline komment
```

### 7. Whitespace

A whitespace (szóköz, tab, sortörés) figyelmen kívül hagyva, kivéve tokenek elválasztásakor.

## Teljes Példa Program

```
// Fibonacci számok rekurzív és iteratív számítása

// Rekurzív verzió
function fib_recursive(n) {
    if (n <= 1) {
        return n;
    }
    return fib_recursive(n - 1) + fib_recursive(n - 2);
}

// Iteratív verzió
function fib_iterative(n) {
    if (n <= 1) {
        return n;
    }
    
    a = 0;
    b = 1;
    i = 2;
    
    while (i <= n) {
        temp = a + b;
        a = b;
        b = temp;
        i = i + 1;
    }
    
    return b;
}

// Tesztelés
n = 10;
result_rec = fib_recursive(n);
result_iter = fib_iterative(n);

// Mindkettő 55-öt kell adjon
```

## Hibaüzenetek

### Parsázási Hibák

- **Szintaktikai hibák**: A nyelvtan nem illeszkedik
  ```
  x = 10  // Hiányzik a pontosvessző
  ```

### Futási Hibák

- **Definiálatlan változó**:
  ```
  x = y + 5;  // Ha y nincs definiálva
  ```

- **Definiálatlan függvény**:
  ```
  result = unknown_function(10);
  ```

- **Rossz paraméterszám**:
  ```
  function add(a, b) { return a + b; }
  result = add(10);  // Csak 1 argumentum, 2 kellene
  ```

- **Nullával való osztás**:
  ```
  x = 10 / 0;
  ```

- **Végtelen ciklus**:
  ```
  while (1) { }  // 10000 iteráció után leáll
  ```