from lark import Lark, exceptions
from parser import Interpreter, load_grammar
import sys
import codecs

if sys.platform == 'win32':
    if hasattr(sys.stdout, 'buffer'):
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')


class REPL:    
    def __init__(self):
        grammar = load_grammar()
        self.parser = Lark(grammar, parser='lalr', start='program')
        self.statement_parser = Lark(grammar, parser='lalr', start='statement')
        self.interpreter = None
        self.code_lines = []
        
    def run(self):
        # REPL fo ciklus
        print("=" * 60)
        print("Nyelvi Komplexitas Parser")
        print("=" * 60)
        print()
        print("Parancsok:")
        print("  .help      - Segitseg megjelenitese")
        print("  .vars      - Valtozok listazasa")
        print("  .funcs     - Fuggvenyek listazasa")
        print("  .clear     - Kornyezet torlese")
        print("  .code      - Eddig irt kod megjelenitese")
        print("  .run       - Teljes kod ujrafuttatasa")
        print("  .exit      - Kilepes")
        print()
        print("Irj be utasitasokat, vagy tobb soros kodot (ures sor befejezi):")
        print()
        
        while True:
            try:
                # Prompt megjelenitese
                if not self.code_lines:
                    line = input(">>> ")
                else:
                    line = input("... ")
                
                # Parancsok kezelese
                if line.strip().startswith('.'):
                    self.handle_command(line.strip())
                    continue
                
                # Ha ures sor es van beirt kod, vegrehajtas
                if not line.strip() and self.code_lines:
                    self.execute_code()
                    self.code_lines = []
                    continue
                
                # Egyszeru utasitas vagy kod gyujtese
                if line.strip():
                    self.code_lines.append(line)
                    
                    # Probaljuk meg egyetlen utasitaskent ertelmezni
                    if self.is_complete_statement(line):
                        self.execute_code()
                        self.code_lines = []
                        
            except KeyboardInterrupt:
                print("\n\nCtrl+C menyomva. .exit parancs a kilepeshez.")
                self.code_lines = []
            except EOFError:
                print("\n\nNa csa!")
                break
    
    def is_complete_statement(self, code):
        # Ellenorzi, hogy egy teljes utasitasirol van-e szo
        code = code.strip()
        # Egyszerű utasítások pontosvesszővel végződnek
        if code.endswith(';'):
            return True
        # Függvény definíció vagy vezérlési szerkezet zárójellel végződik
        if code.endswith('}'):
            return True
        return False
    
    def execute_code(self):
        # Kód végrehajtása
        if not self.code_lines:
            return
        
        code = '\n'.join(self.code_lines)
        
        try:
            # Parsazas
            tree = self.parser.parse(code)
            
            # Interpreter letrehozasa vagy hasznalata
            if self.interpreter is None:
                self.interpreter = Interpreter(tree)
            else:
                # Meglévő interpreter használata (változók és függvények megmaradnak)
                self.interpreter.tree = tree
            
            # Végrehajtás
            self.interpreter.execute()
            
            print("\u2713 Vegrehajtva")
            
        except exceptions.LarkError as e:
            print(f"\u2717 Szintaktikai hiba: {e}")
        except Exception as e:
            print(f"\u2717 Futasi hiba: {e}")
    
    def handle_command(self, command):
        # REPL parancsok kezelése
        if command == '.help':
            print("\nElerheto parancsok:")
            print("  .help      - Ez a segitseg")
            print("  .vars      - Aktualis valtozok kilistazas")
            print("  .funcs     - Definialt fuggvenyek listazasa")
            print("  .clear     - Valtozok es fuggvenyek torlese")
            print("  .code      - Eddig beirt kod megjelenitese")
            print("  .run       - Teljes kod ujrafuttatasa")
            print("  .exit      - Kilepes a REPL-bol")
            print()
            
        elif command == '.vars':
            if self.interpreter and self.interpreter.variables:
                print("\nAktualis valtozok:")
                for name, value in sorted(self.interpreter.variables.items()):
                    print(f"  {name} = {value}")
                print()
            else:
                print("\nNincs definialt valtozo.\n")
        
        elif command == '.funcs':
            if self.interpreter and self.interpreter.functions:
                print("\nDefinialt fuggvenyek:")
                for name, func in sorted(self.interpreter.functions.items()):
                    params = ', '.join(func['params'])
                    print(f"  {name}({params})")
                print()
            else:
                print("\nNincs definialt fuggveny.\n")
        
        elif command == '.clear':
            self.interpreter = None
            self.code_lines = []
            print("\n\u2713 Kornyezet torolve.\n")
        
        elif command == '.code':
            if self.code_lines:
                print("\nBeirt kod:")
                for i, line in enumerate(self.code_lines, 1):
                    print(f"  {i:3d} | {line}")
                print()
            else:
                print("\nNincs beirt kod.\n")
        
        elif command == '.run':
            if self.code_lines:
                print("\n\u25B6 Kod futtatasa...\n")
                self.execute_code()
                print()
            else:
                print("\nNincs kod a futtatasahoz.\n")
        
        elif command == '.exit':
            print("\nNa csa!")
            sys.exit(0)
        
        else:
            print(f"\n\u2717 Ismeretlen parancs: {command}")
            print("Hasznald a .help parancsot a sugohoz.\n")


def main():
    # Főprogram
    repl = REPL()
    repl.run()


if __name__ == "__main__":
    main()
