¡Hecho! Te dejo dos versiones sin consejos y con un toque de emojis: primero en inglés (para tu repo), y debajo la traducción al español por si la quieres tener a mano.

# INDEFINIDAS — Indefinite Integral Calculator (Tkinter + SymPy) 🧮✨

A modern desktop app to compute **symbolic indefinite integrals**, verify results by differentiation, and **plot** both the original function *f(x)* and its antiderivative 📈

## Features 🚀
- **Symbolic integration** powered by SymPy, with automatic simplification 🔢
- **One-click verification**: differentiates ∫f(x)dx and compares with f(x) ✅
- **Dual plots**: f(x) and ∫f(x)dx with adjustable x-range (default −10 to 10) 📊
- **History panel** to review, reload, and clear past calculations 🗂️
- **Examples window** with ready-to-try inputs and notation reminders 💡
- Polished **Tkinter UI** with themed styles and responsive layout 🎨

## Project Structure 📁


INDEFINIDAS/
├── indefinidas.py
└── Guía para INDEFINIDAS de Python.pdf


## Requirements 🧰
- Python **3.8+**
- Packages: `sympy`, `matplotlib`, `numpy`
- Tkinter available in your environment (Linux: `python3-tk`)

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install sympy matplotlib numpy
# Linux only if needed:
# sudo apt-get install -y python3-tk

Run ▶️
python indefinidas.py

Usage 📝

Use x as the variable, e.g., x**2 + 3*x + 1

Powers with ** (not ^)

Common functions: sin(x), cos(x), tan(x), exp(x), log(x), sqrt(x)

Buttons (UI in Spanish): Calcular Integral, Verificar, Graficar, Actualizar, Historial, Ejemplos

Notation Quick Guide 🔍

3*x**2 ↔︎ 
3
𝑥
2
3x
2

exp(x) ↔︎ 
𝑒
𝑥
e
x

log(x) ↔︎ 
ln
⁡
𝑥
lnx

sqrt(x) ↔︎ 
𝑥
x
	​


Troubleshooting 🧯

Parse errors: check ** for powers and * for multiplication

Blank/NaN plots: function may be undefined in the chosen range

GUI doesn’t start on Linux: install python3-tk or ensure a desktop session

Acknowledgments 🙌

Built with Tkinter, SymPy, and Matplotlib
