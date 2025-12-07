from lark import Lark, exceptions, Tree, Token
import sys
from pathlib import Path

if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')


class Interpreter:
    # AST ertelmezo a nyelvi elemek kifejezesekhez
    
    def __init__(self, tree):
        self.tree = tree
        self.variables = {}
        self.functions = {}
        self.return_value = None
    
    def execute(self):
        # Program végrehajtása
        return self.visit_program(self.tree)
    
    def visit_program(self, node):
        # Program node feldolgozása
        for child in node.children:
            self.visit(child)
            if self.return_value is not None:
                break
        return None
    
    def visit(self, node):
        # Általános visitor
        if isinstance(node, Token):
            return node.value
        
        if not isinstance(node, Tree):
            return node
        
        method_name = f'visit_{node.data}'
        if hasattr(self, method_name):
            return getattr(self, method_name)(node)
        else:
            raise ValueError(f"Nincs feldolgozo metodus: {node.data}")
    
    def visit_assignment(self, node):
        # Értékadás feldolgozása
        name = str(node.children[0])
        value = self.visit(node.children[1])
        self.variables[name] = value
        return value
    
    def visit_function_def(self, node):
        # Függvény definíció feldolgozása
        name = str(node.children[0])
        params = []
        body_start = 1
        if len(node.children) > 1 and isinstance(node.children[1], Tree):
            if node.children[1].data == 'parameter_list':
                params = [str(p) for p in node.children[1].children]
                body_start = 2
        
        body = node.children[body_start:]
        
        self.functions[name] = {
            'params': params,
            'body': body
        }
        return None
    
    def visit_function_call(self, node):
        # Fuggvenyhivas feldolgozasa
        name = str(node.children[0])

        if name == 'print':
            arguments = []
            if len(node.children) > 1 and isinstance(node.children[1], Tree):
                if node.children[1].data == 'argument_list':
                    for arg in node.children[1].children:
                        arguments.append(self.visit(arg))

            out_items = []
            for a in arguments:
                if isinstance(a, bool):
                    out_items.append(str(a))
                elif isinstance(a, float):
                    out_items.append(str(a))
                else:
                    out_items.append(str(a))

            print(' '.join(out_items))
            return 0.0

        if name not in self.functions:
            raise NameError(f"Fuggveny '{name}' nem definialt")
        
        func = self.functions[name]
        arguments = []
        
        if len(node.children) > 1 and isinstance(node.children[1], Tree):
            if node.children[1].data == 'argument_list':
                for arg in node.children[1].children:
                    arguments.append(self.visit(arg))
        
        if len(arguments) != len(func['params']):
            raise ValueError(f"Fuggveny '{name}' {len(func['params'])} parametert var, de {len(arguments)} lett megadva")
        
        old_vars = self.variables.copy()
        for param, arg in zip(func['params'], arguments):
            self.variables[param] = arg
        for stmt in func['body']:
            self.visit(stmt)
            if self.return_value is not None:
                break
        
        result = self.return_value
        self.return_value = None
        self.variables = old_vars
        
        return result if result is not None else 0.0
    
    def visit_func_call_expr(self, node):
        # Fuggvenyhivas kifejezeskent
        return self.visit_function_call(node)
    
    def visit_if_statement(self, node):
        # If-else feldolgozasa
        condition = self.visit(node.children[0])
        
        then_statements = []
        else_statements = []
        
        i = 1
        while i < len(node.children):
            child = node.children[i]
            if isinstance(child, Tree) and child.data == 'else_block':
                else_statements = child.children
                break
            else:
                then_statements.append(child)
            i += 1
        
        if condition:
            for stmt in then_statements:
                self.visit(stmt)
                if self.return_value is not None:
                    break
        else:
            for stmt in else_statements:
                self.visit(stmt)
                if self.return_value is not None:
                    break
        
        return None
    
    def visit_while_statement(self, node):
        # While ciklus feldolgozasa
        condition_node = node.children[0]
        statements = node.children[1:]
        
        max_iterations = 10000
        iterations = 0
        
        while iterations < max_iterations:
            condition = self.visit(condition_node)
            if not condition:
                break
            
            for stmt in statements:
                self.visit(stmt)
                if self.return_value is not None:
                    return None
            
            iterations += 1
        
        if iterations >= max_iterations:
            raise RuntimeError("Vegtelen ciklus detektalva!")
        
        return None
    
    def visit_return_statement(self, node):
        # Return utasitas
        if len(node.children) > 0:
            self.return_value = self.visit(node.children[0])
        else:
            self.return_value = 0.0
        return self.return_value
    
    def visit_expression(self, node):
        # Kifejezes feldolgozasa
        return self.visit(node.children[0])
    
    def visit_comparison(self, node):
        # Osszehasonlitas
        return self.visit(node.children[0])
    
    def visit_add_expr(self, node):
        # Osszeadas/kivonas
        return self.visit(node.children[0])
    
    def visit_mul_expr(self, node):
        # Szorzas/osztas
        return self.visit(node.children[0])
    
    def visit_unary_expr(self, node):
        # Unaris kifejezes
        return self.visit(node.children[0])
    
    def visit_atom(self, node):
        # Atom feldolgozasa
        return self.visit(node.children[0])
    
    def visit_number(self, node):
        # Szam
        return float(node.children[0])
    
    def visit_var(self, node):
        # Valtozo
        name = str(node.children[0])
        if name not in self.variables:
            raise NameError(f"Valtozo '{name}' nem definialt")
        return self.variables[name]
    
    def visit_add(self, node):
        # Osszeadas
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        return left + right
    
    def visit_sub(self, node):
        # Kivonas
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        return left - right
    
    def visit_mul(self, node):
        # Szorzas
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        return left * right
    
    def visit_div(self, node):
        # Osztas
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        if right == 0:
            raise ValueError("Nullaval valo osztas!")
        return left / right
    
    def visit_mod(self, node):
        # Maradek
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        return left % right
    
    def visit_neg(self, node):
        # Negalas
        value = self.visit(node.children[0])
        return -value
    
    def visit_eq(self, node):
        # Egyenloseg
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        return float(left == right)
    
    def visit_neq(self, node):
        # Nem egyenlo
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        return float(left != right)
    
    def visit_lt(self, node):
        # Kisebb
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        return float(left < right)
    
    def visit_gt(self, node):
        # Nagyobb
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        return float(left > right)
    
    def visit_lte(self, node):
        # Kisebb vagy egyenlo
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        return float(left <= right)
    
    def visit_gte(self, node):
        # Nagyobb vagy egyenlo
        left = self.visit(node.children[0])
        right = self.visit(node.children[1])
        return float(left >= right)
    
    def visit_statement(self, node):
        # Statement wrapper
        return self.visit(node.children[0])
    
    def visit_parameter_list(self, node):
        # Parameter lista - nem kell feldolgozni
        pass
    
    def visit_argument_list(self, node):
        # Argument lista - kulon kezeljuk
        pass
    
    def visit_else_block(self, node):
        # Else blokk - nem kell feldolgozni kozvetlenul
        pass


def load_grammar():
    # Nyelvtan betoltese
    grammar_path = Path(__file__).parent / "grammar.lark"
    with open(grammar_path, 'r', encoding='utf-8') as f:
        return f.read()


def parse_file(filename):
    # Fajl parsazasa es ertelmezese
    try:
        grammar = load_grammar()
        parser = Lark(grammar, parser='lalr', start='program')
        
        with open(filename, 'r', encoding='utf-8') as f:
            source_code = f.read()
        
        print(f"Fajl parsazasa: {filename}")
        print("-" * 60)
        
        try:
            tree = parser.parse(source_code)
            print("\u2713 Parsazas sikeres!")
            print("\nSzintaxisfa:")
            print(tree.pretty())
            print("-" * 60)
            
            print("\nProgram vegrehajtasa:")
            print("-" * 60)
            interpreter = Interpreter(tree)
            interpreter.execute()
            
            print("\nVegso valtozok:")
            for var, value in sorted(interpreter.variables.items()):
                print(f"  {var} = {value}")
            
            print("\nDefinialt fuggvenyek:")
            for func_name, func_data in sorted(interpreter.functions.items()):
                params = ", ".join(func_data['params'])
                print(f"  {func_name}({params})")
            
            return True
            
        except exceptions.LarkError as e:
            print(f"\u2717 Parsazasi hiba:")
            print(f"  {e}")
            return False
            
    except FileNotFoundError:
        print(f"\u2717 Hiba: A fajl nem talalhato: {filename}")
        return False
    except Exception as e:
        print(f"\u2717 Futasi hiba: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    # Fo program
    if len(sys.argv) < 2:
        print("Hasznalat: python parser.py <forrasfajl>")
        print("\nPelda:")
        print("  python parser.py examples/example1.txt")
        sys.exit(1)
    
    filename = sys.argv[1]
    success = parse_file(filename)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
