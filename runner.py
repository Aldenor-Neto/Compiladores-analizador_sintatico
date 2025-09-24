import os
from tokens_and_cases import CASES
from parser import Parser
from draw_tree import draw_tree
import ast_nodes as ast

OUT_DIR = "trees"
os.makedirs(OUT_DIR, exist_ok=True)

def run_case(name, desc, toks):
    print("\n" + "="*70)
    print(f"[CASO] {name} — {desc}")
    parser = Parser(toks)
    prog, errors = parser.parse_program()

    if errors:
        print("[RESULTADO] ERROS SINTÁTICOS")
        for e in errors:
            print(f"  - {e.msg} @ {e.line}:{e.col}")
        print("[AST (parcial)]")
        
        print(f"[ÁRVORES] Parcial do programa não salva devido a erros")
    else:
        print("[RESULTADO] OK — AST construída")
        
        fname = os.path.join(OUT_DIR, f"{name}.png")
        try:
            draw_tree(prog, fname)
            print(f"[ÁRVORES] salva em '{fname}'")
        except Exception as ex:
            print(f"[ÁRVORES] não foi possível salvar {fname}: {ex}")

def main():
    print("=== SUÍTE DE TESTES DO PARSER ===")
    for name, desc, toks in CASES:
        run_case(name, desc, toks)

if __name__ == "__main__":
    main()
