# Nyelvtani Szerkezetek Elemzese

## A projekt megfelelosege a kovetelmenyeknek

### 1. KULCSSZAVAK es SZIMBOLUMOK

#### Kulcsszavak (Keywords):
1. `function` - fuggveny definicio
2. `if` - felteteles elagazas
3. `else` - alternativ ag
4. `while` - ciklus
5. `return` - ertek visszaadasa

#### Operatorok es Szimbolumok:
1. `=` - ertekadas
2. `+` - osszeadas
3. `-` - kivonas, negalas
4. `*` - szorzas
5. `/` - osztas
6. `%` - maradek
7. `==` - egyenloseg
8. `!=` - nem egyenlo
9. `<` - kisebb
10. `>` - nagyobb
11. `<=` - kisebb vagy egyenlo
12. `>=` - nagyobb vagy egyenlo
13. `!` - logikai tagadas
14. `(` `)` - zarojel
15. `{` `}` - blokk hatarolo
16. `;` - utasitas lezaro
17. `,` - parameter elvalaszto
18. `//` - egysoros komment
19. `/*` `*/` - tobbsoros komment

---

## 2. SZINTAKTIKAI SZERKEZETEK (10+)

### A. Kotelező szerkezetek (mind megvalosult):

#### 1. **SZEKVENCIA** (Utasitasok sorozata)
```ebnf
program ::= statement+
```
**Pelda:**
```
x = 10;
y = 20;
z = x + y;
```

#### 2. **VALASZTAS** (If-else)
```ebnf
if_statement ::= "if" "(" expression ")" "{" statement* "}" else_block?
else_block ::= "else" "{" statement* "}"
```
**Pelda:**
```
if (x > 10) {
    y = 1;
} else {
    y = 2;
}
```

#### 3. **ISMETLES** (While ciklus)
```ebnf
while_statement ::= "while" "(" expression ")" "{" statement* "}"
```
**Pelda:**
```
while (i < 10) {
    sum = sum + i;
    i = i + 1;
}
```

#### 4. **OPCIONALIS ELEM** (Else ag, parameter lista, return ertek)
- `else_block?` - opcionalis else ag
- `parameter_list?` - opcionalis parameter lista
- `expression?` - opcionalis return ertek
- `argument_list?` - opcionalis argumentum lista

**Pelda:**
```
if (x > 0) {
    y = 1;
}  // else nelkul

function test() {  // parameter nelkul
    return;  // ertek nelkul
}
```

#### 5. **AGGREGACIO** (Parameter lista, argumentum lista)
```ebnf
parameter_list ::= NAME ("," NAME)*
argument_list ::= expression ("," expression)*
```
**Pelda:**
```
function add(a, b, c) {  // aggregalt parameterek
    return a + b + c;
}
result = add(1, 2, 3);  // aggregalt argumentumok
```

---

### B. Tovabbi szintaktikai szerkezetek:

#### 6. **ERTEKADAS (Assignment)**
```ebnf
assignment ::= NAME "=" expression ";"
```

#### 7. **FUGGVENY DEFINICIO**
```ebnf
function_def ::= "function" NAME "(" parameter_list? ")" "{" statement* "}"
```

#### 8. **FUGGVENYHIVAS**
```ebnf
function_call ::= NAME "(" argument_list? ")" ";"
```

#### 9. **RETURN UTASITAS**
```ebnf
return_statement ::= "return" expression? ";"
```

#### 10. **KIFEJEZESEK - Precedencia hierarchia**
```ebnf
expression ::= comparison
comparison ::= add_expr | comparison ("=="|"!="|"<"|">"|"<="|">=") add_expr
add_expr ::= mul_expr | add_expr ("+"|"-") mul_expr
mul_expr ::= unary_expr | mul_expr ("*"|"/"|"%") unary_expr
unary_expr ::= atom | ("-"|"!") unary_expr
atom ::= NUMBER | NAME | NAME "(" argument_list? ")" | "(" expression ")"
```

#### 11. **ZAROJELES KIFEJEZES**
```ebnf
atom ::= "(" expression ")"
```

#### 12. **FUGGVENYHIVAS KIFEJEZESKENT**
```ebnf
atom ::= NAME "(" argument_list? ")"
```

#### 13. **KOMMENTEK**
```ebnf
COMMENT ::= "//" [^\n]*
BLOCK_COMMENT ::= "/*" (.|\n)*? "*/"
```

---

## 3. TESZTESETEK

### A. Pozitiv tesztek (mukodo programok):

1. **example1.txt** - Aritmetikai muveletek, valtozok
2. **example2.txt** - If-else vezerlesi szerkezet
3. **example3.txt** - While ciklus
4. **example4.txt** - Fuggvenyek definicioja es hivasa
5. **example5.txt** - Komplex pelda (Fibonacci)
6. **osszeadas.txt** - Egyszeru osszeadas

### B. Negativ tesztek (hibakezeles):

Megvalosult a `test_negative.py` fajlban:

#### Szintaktikai hibak:
1. Hianyzik a pontosvesszo
2. Ket operator egymas utan
3. Lezaratlan zarojel
4. Hianyzik a fuggveny zaro kapcsos zarojel
5. Hibas if sintaxis

#### Futasi hibak:
6. Definiatatlan valtozo hasznalata
7. Definiatatlan fuggveny hivasa
8. Rossz parameter szam (tul keves)
9. Rossz parameter szam (tul sok)
10. Nullaval valo osztas
11. Vegtelen ciklus

### C. Hibauzenet minoseges:

A parser pontos hibauzeneteket ad:
- **Szintaktikai hiba**: Lark parser reszletes hiba (sor, oszlop)
- **Futasi hibak**:
  - "Valtozo 'x' nem definialt"
  - "Fuggveny 'f' nem definialt"
  - "Fuggveny 'f' N parametert var, de M lett megadva"
  - "Nullaval valo osztas!"
  - "Vegtelen ciklus detektalva!"

---