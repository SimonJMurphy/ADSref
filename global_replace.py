from pathlib import Path

# Define substitutions here
SUBSTITUTIONS = {
    "3 M<SUB>☉</SUB>": r"3\,M$_{\odot}$",
    "T<SUB>eff</SUB>": r"$T_{\rm eff}$",
    "High-frequency Delta Scuti Pulsator in Plausible Spin─Orbit": "High-frequency Delta Scuti Pulsator in Plausible Spin-Orbit",
    "Roche─Lobe Overflow": "Roche-Lobe Overflow",
    r'<inline-formula> <mml:math overflow="scroll"><mml:msub><mml:mrow><mml:mi>$\nu$</mml:mi></mml:mrow><mml:mrow><mml:mi>max</mml:mi></mml:mrow></mml:msub></mml:math> </inline-formula>': r"$\nu_{\rm max}$"
}

def apply_substitutions(text, substitutions):
    for old, new in substitutions.items():
        text = text.replace(old, new)
    return text

def process_tex_file(input_file, output_file=None):
    print(f"\n Applying global substitutions to fix LaTeX titles (global_replace.py)\n")

    input_path = Path("co_author.tex")

    if output_file is None:
        output_file = input_path

    text = input_path.read_text(encoding="utf-8")
    text = apply_substitutions(text, SUBSTITUTIONS)
    Path(output_file).write_text(text, encoding="utf-8")

    print(f"Processed file written to: {output_file}")

if __name__ == "__main__":
    process_tex_file("input.tex")