import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import sympy as sp
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from sympy import symbols, integrate, diff, simplify, latex, sympify
from sympy.parsing.sympy_parser import parse_expr
import warnings
warnings.filterwarnings('ignore')

class IntegralCalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🧮 Calculadora de Integrales Indefinidas")
        self.root.geometry("1400x900")
        self.root.configure(bg='#2c3e50')
        
        # Variables
        self.x = symbols('x')
        self.current_function = None
        self.current_integral = None
        self.history = []
        
        # Configurar estilo
        self.setup_styles()
        
        # Crear interfaz
        self.create_widgets()
        
    def setup_styles(self):
        """Configurar estilos modernos para la aplicación"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colores modernos
        bg_color = '#2c3e50'
        accent_color = '#3498db'
        success_color = '#27ae60'
        warning_color = '#e74c3c'
        text_color = '#ecf0f1'
        
        # Configurar estilos personalizados
        style.configure('Title.TLabel', 
                       font=('Segoe UI', 20, 'bold'),
                       background=bg_color,
                       foreground='#3498db')
        
        style.configure('Heading.TLabel',
                       font=('Segoe UI', 12, 'bold'),
                       background=bg_color,
                       foreground=text_color)
        
        style.configure('Modern.TLabelFrame',
                       background=bg_color,
                       foreground=text_color,
                       borderwidth=2,
                       relief='ridge')
        
        style.configure('Modern.TLabelFrame.Label',
                       background=bg_color,
                       foreground='#3498db',
                       font=('Segoe UI', 11, 'bold'))
        
        style.configure('Modern.TButton',
                       background='#3498db',
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       borderwidth=0,
                       focuscolor='none')
        
        style.map('Modern.TButton',
                 background=[('active', '#2980b9'),
                           ('pressed', '#1f618d')])
        
        style.configure('Success.TButton',
                       background='#27ae60',
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'))
        
        style.map('Success.TButton',
                 background=[('active', '#229954')])
        
        style.configure('Warning.TButton',
                       background='#e74c3c',
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'))
        
    def create_widgets(self):
        """Crear todos los widgets de la interfaz"""
        # Frame principal con degradado visual
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Título con emoji y estilo moderno
        title_frame = tk.Frame(main_frame, bg='#2c3e50')
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(title_frame, 
                              text="🧮 CALCULADORA DE INTEGRALES INDEFINIDAS",
                              font=('Segoe UI', 24, 'bold'),
                              bg='#2c3e50',
                              fg='#3498db')
        title_label.pack()
        
        subtitle_label = tk.Label(title_frame,
                                text="∫ Resuelve integrales simbólicamente y visualízalas ∫",
                                font=('Segoe UI', 12, 'italic'),
                                bg='#2c3e50',
                                fg='#95a5a6')
        subtitle_label.pack(pady=(5, 0))
        
        # Frame de entrada mejorado
        self.create_input_frame(main_frame)
        
        # Frame de botones mejorado
        self.create_button_frame(main_frame)
        
        # Frame contenedor para resultados y gráfica
        content_frame = tk.Frame(main_frame, bg='#2c3e50')
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(15, 0))
        
        # Frame de resultados mejorado
        self.create_result_frame(content_frame)
        
        # Frame de gráfica mejorado
        self.create_plot_frame(content_frame)
        
    def create_input_frame(self, parent):
        """Crear frame de entrada con diseño moderno"""
        input_frame = tk.LabelFrame(parent, 
                                   text="  📝 ENTRADA DE FUNCIÓN  ",
                                   font=('Segoe UI', 12, 'bold'),
                                   bg='#34495e',
                                   fg='#3498db',
                                   bd=2,
                                   relief='groove')
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Frame interno con padding
        inner_frame = tk.Frame(input_frame, bg='#34495e')
        inner_frame.pack(fill=tk.X, padx=20, pady=15)
        
        # Etiqueta con estilo
        label = tk.Label(inner_frame, 
                        text="🔍 Ingresa f(x):",
                        font=('Segoe UI', 12, 'bold'),
                        bg='#34495e',
                        fg='#ecf0f1')
        label.pack(side=tk.LEFT, padx=(0, 15))
        
        # Campo de entrada con estilo moderno
        entry_frame = tk.Frame(inner_frame, bg='#34495e')
        entry_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.function_var = tk.StringVar()
        self.function_entry = tk.Entry(entry_frame, 
                                      textvariable=self.function_var,
                                      font=('Consolas', 12),
                                      bg='#ecf0f1',
                                      fg='#2c3e50',
                                      insertbackground='#3498db',
                                      bd=2,
                                      relief='groove')
        self.function_entry.pack(fill=tk.X, ipady=8)
        self.function_entry.bind('<Return>', lambda e: self.calculate_integral())
        
        # Botón de ejemplos con estilo
        examples_btn = tk.Button(inner_frame,
                               text="💡 Ejemplos",
                               command=self.show_examples,
                               font=('Segoe UI', 10, 'bold'),
                               bg='#9b59b6',
                               fg='white',
                               bd=0,
                               padx=15,
                               cursor='hand2')
        examples_btn.pack(side=tk.RIGHT, padx=(15, 0))
        
    def create_button_frame(self, parent):
        """Crear frame de botones con diseño moderno"""
        button_frame = tk.Frame(parent, bg='#2c3e50')
        button_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Botones con colores y estilos diferentes
        buttons_config = [
            ("🧮 Calcular Integral", self.calculate_integral, '#3498db'),
            ("✅ Verificar", self.verify_integral, '#27ae60'),
            ("📊 Graficar", self.plot_functions, '#e67e22'),
            ("🗑️ Limpiar", self.clear_all, '#e74c3c'),
            ("📚 Historial", self.show_history, '#9b59b6')
        ]
        
        for text, command, color in buttons_config:
            btn = tk.Button(button_frame,
                          text=text,
                          command=command,
                          font=('Segoe UI', 11, 'bold'),
                          bg=color,
                          fg='white',
                          bd=0,
                          padx=20,
                          pady=10,
                          cursor='hand2',
                          relief='raised')
            btn.pack(side=tk.LEFT, padx=8, pady=5)
            
            # Efectos hover
            def on_enter(e, btn=btn, hover_color=self.darken_color(color)):
                btn.configure(bg=hover_color)
            def on_leave(e, btn=btn, orig_color=color):
                btn.configure(bg=orig_color)
            
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
    
    def darken_color(self, color):
        """Oscurecer un color hexadecimal para efecto hover"""
        color_map = {
            '#3498db': '#2980b9',
            '#27ae60': '#229954',
            '#e67e22': '#d35400',
            '#e74c3c': '#c0392b',
            '#9b59b6': '#8e44ad'
        }
        return color_map.get(color, color)
        
    def create_result_frame(self, parent):
        """Crear frame de resultados con mejor diseño"""
        result_frame = tk.LabelFrame(parent, 
                                   text="  📋 RESULTADOS DETALLADOS  ",
                                   font=('Segoe UI', 12, 'bold'),
                                   bg='#34495e',
                                   fg='#27ae60',
                                   bd=2,
                                   relief='groove')
        result_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Área de texto con mejor formato
        text_frame = tk.Frame(result_frame, bg='#34495e')
        text_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        self.result_text = scrolledtext.ScrolledText(text_frame, 
                                                    width=55, height=25,
                                                    font=('Consolas', 11),
                                                    bg='#2c3e50',
                                                    fg='#ecf0f1',
                                                    insertbackground='#3498db',
                                                    selectbackground='#3498db',
                                                    selectforeground='white',
                                                    bd=2,
                                                    relief='sunken')
        self.result_text.pack(fill=tk.BOTH, expand=True)
        
        # Mensaje inicial
        welcome_msg = """
╔══════════════════════════════════════════════════════╗
║          🎯 BIENVENIDO A LA CALCULADORA              ║
║              DE INTEGRALES INDEFINIDAS               ║
╚══════════════════════════════════════════════════════╝

📝 INSTRUCCIONES:
   • Ingresa una función en el campo superior
   • Presiona 'Calcular Integral' o Enter
   • Los resultados aparecerán aquí organizados

💡 NOTACIÓN:
   • 3*x**2  es lo mismo que  3x²
   • exp(x)  es lo mismo que  eˣ
   • log(x)  es lo mismo que  ln(x)

🚀 ¡Empieza ingresando una función como: x**2 + 3*x + 1
        """
        
        self.result_text.insert('1.0', welcome_msg)
        
    def create_plot_frame(self, parent):
        """Crear frame para gráficas con mejor diseño"""
        plot_frame = tk.LabelFrame(parent, 
                                  text="  📊 VISUALIZACIÓN GRÁFICA  ",
                                  font=('Segoe UI', 12, 'bold'),
                                  bg='#34495e',
                                  fg='#e67e22',
                                  bd=2,
                                  relief='groove')
        plot_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Frame para la figura
        fig_frame = tk.Frame(plot_frame, bg='#34495e')
        fig_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(15, 5))
        
        # Crear figura con estilo oscuro
        self.fig = Figure(figsize=(8, 6), dpi=80)
        self.fig.patch.set_facecolor('#2c3e50')
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=fig_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Controles de gráfica con mejor diseño
        controls_frame = tk.Frame(plot_frame, bg='#34495e')
        controls_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        
        tk.Label(controls_frame, 
                text="🎯 Rango de x:",
                font=('Segoe UI', 10, 'bold'),
                bg='#34495e',
                fg='#ecf0f1').pack(side=tk.LEFT)
        
        self.x_min_var = tk.StringVar(value="-10")
        min_entry = tk.Entry(controls_frame, 
                           textvariable=self.x_min_var, 
                           width=6,
                           font=('Consolas', 10),
                           bg='#ecf0f1',
                           bd=1)
        min_entry.pack(side=tk.LEFT, padx=(10, 5))
        
        tk.Label(controls_frame, 
                text="a",
                font=('Segoe UI', 10),
                bg='#34495e',
                fg='#ecf0f1').pack(side=tk.LEFT, padx=5)
        
        self.x_max_var = tk.StringVar(value="10")
        max_entry = tk.Entry(controls_frame, 
                           textvariable=self.x_max_var, 
                           width=6,
                           font=('Consolas', 10),
                           bg='#ecf0f1',
                           bd=1)
        max_entry.pack(side=tk.LEFT, padx=(5, 10))
        
        update_btn = tk.Button(controls_frame,
                             text="🔄 Actualizar",
                             command=self.update_plot,
                             font=('Segoe UI', 9, 'bold'),
                             bg='#16a085',
                             fg='white',
                             bd=0,
                             padx=15,
                             cursor='hand2')
        update_btn.pack(side=tk.LEFT)
        
    def parse_function(self, func_str):
        """Convertir string a función simbólica"""
        try:
            # Reemplazos comunes
            func_str = func_str.replace('^', '**')
            func_str = func_str.replace('sen', 'sin')
            func_str = func_str.replace('ln', 'log')
            func_str = func_str.replace('e^', 'exp')
            
            func = parse_expr(func_str, transformations='all')
            return func
        except Exception as e:
            messagebox.showerror("❌ Error", f"Error al parsear la función: {e}")
            return None
    
    def calculate_integral(self):
        """Calcular la integral indefinida"""
        func_str = self.function_var.get().strip()
        if not func_str:
            messagebox.showwarning("⚠️ Advertencia", "Por favor ingresa una función")
            return
        
        func = self.parse_function(func_str)
        if func is None:
            return
        
        try:
            # Calcular integral
            integral_result = integrate(func, self.x)
            
            # Guardar resultados
            self.current_function = func
            self.current_integral = integral_result
            
            # Mostrar resultados con mejor formato
            self.display_results(func, integral_result, func_str)
            
            # Agregar al historial
            self.history.append({
                'input': func_str,
                'function': func,
                'integral': integral_result
            })
            
            # Graficar automáticamente
            self.plot_functions()
            
        except Exception as e:
            messagebox.showerror("❌ Error", f"Error al calcular la integral: {e}")
    
    def display_results(self, func, integral, input_str):
        """Mostrar resultados con formato mejorado y separado"""
        self.result_text.delete('1.0', tk.END)
        
        result = f"""
╔══════════════════════════════════════════════════════╗
║                  🎯 NUEVO CÁLCULO                    ║
╚══════════════════════════════════════════════════════╝

📝 ENTRADA DEL USUARIO:
   └─ Expresión ingresada: {input_str}

🔍 FUNCIÓN INTERPRETADA:
   └─ f(x) = {func}

╔══════════════════════════════════════════════════════╗
║                   📊 RESULTADO                       ║
╚══════════════════════════════════════════════════════╝

🧮 INTEGRAL INDEFINIDA:
   └─ ∫ f(x) dx = {integral} + C

📐 NOTACIÓN LATEX:
   └─ {latex(integral)} + C

╔══════════════════════════════════════════════════════╗
║                  💡 INFORMACIÓN                      ║
╚══════════════════════════════════════════════════════╝

ℹ️  RECUERDA: 
   • La constante C puede tomar cualquier valor real
   • Esta es la familia de todas las antiderivadas de f(x)

✅ PRÓXIMOS PASOS:
   • Haz clic en "Verificar" para comprobar el resultado
   • La gráfica se actualiza automáticamente
   • Puedes cambiar el rango de visualización abajo

{"═" * 54}
"""
        
        self.result_text.insert(tk.END, result)
    
    def verify_integral(self):
        """Verificar la integral derivando con mejor formato"""
        if self.current_function is None or self.current_integral is None:
            messagebox.showwarning("⚠️ Advertencia", "Primero calcula una integral")
            return
        
        try:
            derivative = diff(self.current_integral, self.x)
            simplified_derivative = simplify(derivative)
            simplified_original = simplify(self.current_function)
            
            verification = f"""

╔══════════════════════════════════════════════════════╗
║                  ✅ VERIFICACIÓN                     ║
╚══════════════════════════════════════════════════════╝

🔍 PROCESO DE VERIFICACIÓN:
   Derivamos la integral para recuperar la función original

📊 DERIVADA DE LA INTEGRAL:
   └─ d/dx[{self.current_integral}] = {simplified_derivative}

🎯 FUNCIÓN ORIGINAL:
   └─ f(x) = {simplified_original}

╔══════════════════════════════════════════════════════╗
║                    🏆 RESULTADO                      ║
╚══════════════════════════════════════════════════════╝
"""
            
            if simplified_derivative.equals(simplified_original):
                verification += """
✅ ¡VERIFICACIÓN EXITOSA!
   └─ La integral calculada es CORRECTA
   └─ La derivada coincide exactamente con f(x)

🎉 ¡Excelente! El cálculo es matemáticamente válido.
"""
            else:
                verification += """
⚠️  DIFERENCIAS DETECTADAS
   └─ Posibles causas:
      • Simplificaciones algebraicas diferentes
      • Constantes de integración
      • Formas equivalentes de la misma función

💡 TIP: Las funciones pueden ser equivalentes aunque 
        se vean diferentes algebraicamente.
"""
            
            verification += f"\n{'═' * 54}\n"
            
            self.result_text.insert(tk.END, verification)
            self.result_text.see(tk.END)
            
        except Exception as e:
            messagebox.showerror("❌ Error", f"Error en la verificación: {e}")
    
    def plot_functions(self):
        """Graficar la función y su integral con estilo mejorado"""
        if self.current_function is None or self.current_integral is None:
            return
        
        try:
            # Limpiar figura
            self.fig.clear()
            
            # Obtener rango
            x_min = float(self.x_min_var.get())
            x_max = float(self.x_max_var.get())
            
            # Crear valores
            x_vals = np.linspace(x_min, x_max, 1000)
            
            # Convertir a funciones numéricas
            f_numeric = sp.lambdify(self.x, self.current_function, 'numpy')
            integral_numeric = sp.lambdify(self.x, self.current_integral, 'numpy')
            
            # Evaluar funciones con manejo de errores
            try:
                y_original = f_numeric(x_vals)
                y_integral = integral_numeric(x_vals)
            except Exception:
                y_original = []
                y_integral = []
                for x_val in x_vals:
                    try:
                        y_original.append(float(f_numeric(x_val)))
                        y_integral.append(float(integral_numeric(x_val)))
                    except:
                        y_original.append(np.nan)
                        y_integral.append(np.nan)
                
                y_original = np.array(y_original)
                y_integral = np.array(y_integral)
            
            # Crear subplots con estilo oscuro
            ax1 = self.fig.add_subplot(211, facecolor='#34495e')
            ax1.plot(x_vals, y_original, '#3498db', linewidth=3, label=f'f(x) = {self.current_function}')
            ax1.grid(True, alpha=0.3, color='#7f8c8d')
            ax1.set_ylabel('f(x)', color='#ecf0f1', fontweight='bold')
            ax1.set_title('🔵 Función Original', color='#3498db', fontweight='bold', pad=15)
            ax1.legend(facecolor='#2c3e50', edgecolor='#3498db', labelcolor='#ecf0f1')
            ax1.axhline(y=0, color='#e74c3c', linewidth=1, alpha=0.7)
            ax1.axvline(x=0, color='#e74c3c', linewidth=1, alpha=0.7)
            ax1.tick_params(colors='#ecf0f1')
            
            ax2 = self.fig.add_subplot(212, facecolor='#34495e')
            ax2.plot(x_vals, y_integral, '#e74c3c', linewidth=3, label=f'∫f(x)dx = {self.current_integral}')
            ax2.grid(True, alpha=0.3, color='#7f8c8d')
            ax2.set_xlabel('x', color='#ecf0f1', fontweight='bold')
            ax2.set_ylabel('∫f(x)dx', color='#ecf0f1', fontweight='bold')
            ax2.set_title('🔴 Integral Indefinida (sin constante C)', color='#e74c3c', fontweight='bold', pad=15)
            ax2.legend(facecolor='#2c3e50', edgecolor='#e74c3c', labelcolor='#ecf0f1')
            ax2.axhline(y=0, color='#e74c3c', linewidth=1, alpha=0.7)
            ax2.axvline(x=0, color='#e74c3c', linewidth=1, alpha=0.7)
            ax2.tick_params(colors='#ecf0f1')
            
            self.fig.tight_layout()
            self.canvas.draw()
            
        except Exception as e:
            messagebox.showerror("❌ Error", f"Error al graficar: {e}")
    
    def update_plot(self):
        """Actualizar la gráfica con nuevo rango"""
        if self.current_function is not None and self.current_integral is not None:
            self.plot_functions()
    
    def clear_all(self):
        """Limpiar todo con mensaje de confirmación"""
        self.function_var.set("")
        self.result_text.delete('1.0', tk.END)
        self.fig.clear()
        self.canvas.draw()
        self.current_function = None
        self.current_integral = None
        
        # Restaurar mensaje de bienvenida
        welcome_msg = """
╔══════════════════════════════════════════════════════╗
║             🗑️ CALCULADORA LIMPIADA                 ║
╚══════════════════════════════════════════════════════╝

✅ Todo ha sido reiniciado correctamente.

📝 Puedes ingresar una nueva función para calcular.

💡 Ejemplos para probar:
   • x**2 + 3*x + 1
   • sin(x)
   • exp(x)
   • x*sin(x)
        """
        
        self.result_text.insert('1.0', welcome_msg)
    
    def show_examples(self):
        """Mostrar ventana con ejemplos mejorada"""
        examples_window = tk.Toplevel(self.root)
        examples_window.title("💡 Ejemplos de Funciones")
        examples_window.geometry("700x500")
        examples_window.configure(bg='#2c3e50')
        examples_window.resizable(False, False)
        
        # Frame principal
        main_frame = tk.Frame(examples_window, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título
        title = tk.Label(main_frame,
                        text="💡 EJEMPLOS DE FUNCIONES PARA INTEGRAR",
                        font=('Segoe UI', 16, 'bold'),
                        bg='#2c3e50',
                        fg='#f39c12')
        title.pack(pady=(0, 20))
        
        # Área de texto con ejemplos
        examples_text = scrolledtext.ScrolledText(main_frame, 
                                                width=80, height=25,
                                                font=('Consolas', 11),
                                                bg='#34495e',
                                                fg='#ecf0f1',
                                                bd=2,
                                                relief='sunken')
        examples_text.pack(fill=tk.BOTH, expand=True)
        
        examples = """
╔══════════════════════════════════════════════════════════════════╗
║                    💡 GUÍA DE FUNCIONES                          ║
╚══════════════════════════════════════════════════════════════════╝

🔵 POLINOMIOS (Perfectos para empezar):
   • x**2 + 3*x + 1
   • 2*x**3 + 5*x**2 - 3*x + 7
   • x**4 - 2*x**3 + 3*x**2 + 4*x - 5

🟢 EXPONENCIALES (Resultados elegantes):
   • exp(x)           ← Función exponencial natural
   • 2**x             ← Exponencial base 2
   • exp(-x)          ← Exponencial decreciente
   • x*exp(x)         ← Producto con polinomio

🔴 TRIGONOMÉTRICAS (Gráficas hermosas):
   • sin(x)           ← Seno
   • cos(x)           ← Coseno
   • tan(x)           ← Tangente (¡cuidado con discontinuidades!)
   • sin(x)*cos(x)    ← Producto trigonométrico
   • x*sin(x)         ← Integración por partes

🟡 LOGARÍTMICAS (Más avanzadas):
   • log(x)           ← Logaritmo natural
   • x*log(x)         ← Producto con polinomio

🟣 RACIONALES (Fracciones):
   • 1/x              ← Función básica (da log(x))
   • 1/(x**2 + 1)     ← Da arctan(x)
   • x/(x**2 + 1)     ← Combinación interesante

🟠 CON RAÍCES:
   • sqrt(x)          ← Raíz cuadrada
   • x**(1/3)         ← Raíz cúbica
   • sqrt(1 - x**2)   ← Función trigonométrica inversa

🎯 RECOMENDADAS PARA IMPRESIONAR:
   • 3*x**3 + 2*x**2 - 4*x + 1    ← Polinomio completo
   • exp(x)*cos(x)                ← Muy elegante
   • x**5 - 3*x**3 + 2*x          ← Curvas espectaculares

╔══════════════════════════════════════════════════════════════════╗
║                        📝 NOTACIÓN IMPORTANTE                   ║
╚══════════════════════════════════════════════════════════════════╝

✅ EQUIVALENCIAS (todas son iguales):
   • 3*x**2   =   3x²      ← Correcto en Python
   • exp(x)   =   eˣ       ← Función exponencial
   • log(x)   =   ln(x)    ← Logaritmo natural
   • sqrt(x)  =   √x       ← Raíz cuadrada

❌ ERRORES COMUNES A EVITAR:
   • 3x^2     ← Usar 3*x**2 en su lugar
   • e^x      ← Usar exp(x) en su lugar
   • ln(x)    ← Usar log(x) en su lugar

🎯 CONSEJOS:
   • Usa paréntesis para mayor claridad: (x+1)**2
   • Para funciones complejas, divide en partes simples
   • Si hay error, revisa la sintaxis de potencias (**)

💡 ¡EMPIEZA CON ALGO SIMPLE COMO: x**2 + 1
        """
        
        examples_text.insert('1.0', examples)
        examples_text.config(state='disabled')
        
        # Frame de botones
        button_frame = tk.Frame(main_frame, bg='#2c3e50')
        button_frame.pack(pady=(15, 0))
        
        # Botón para cerrar
        close_btn = tk.Button(button_frame,
                            text="❌ Cerrar",
                            command=examples_window.destroy,
                            font=('Segoe UI', 11, 'bold'),
                            bg='#e74c3c',
                            fg='white',
                            bd=0,
                            padx=20,
                            pady=8,
                            cursor='hand2')
        close_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Botón para usar ejemplo
        def use_example():
            self.function_var.set("x**2 + 3*x + 1")
            examples_window.destroy()
            self.calculate_integral()
        
        example_btn = tk.Button(button_frame,
                              text="🚀 Usar Ejemplo",
                              command=use_example,
                              font=('Segoe UI', 11, 'bold'),
                              bg='#27ae60',
                              fg='white',
                              bd=0,
                              padx=20,
                              pady=8,
                              cursor='hand2')
        example_btn.pack(side=tk.LEFT)
    
    def show_history(self):
        """Mostrar historial con diseño mejorado"""
        if not self.history:
            messagebox.showinfo("📚 Historial", "No hay funciones en el historial")
            return
        
        history_window = tk.Toplevel(self.root)
        history_window.title("📚 Historial de Cálculos")
        history_window.geometry("1000x600")
        history_window.configure(bg='#2c3e50')
        
        # Frame principal
        main_frame = tk.Frame(history_window, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título
        title = tk.Label(main_frame,
                        text="📚 HISTORIAL DE CÁLCULOS REALIZADOS",
                        font=('Segoe UI', 16, 'bold'),
                        bg='#2c3e50',
                        fg='#9b59b6')
        title.pack(pady=(0, 20))
        
        # Frame para la tabla
        table_frame = tk.Frame(main_frame, bg='#2c3e50')
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Configurar Treeview con estilo
        style = ttk.Style()
        style.configure("History.Treeview",
                       background='#34495e',
                       foreground='#ecf0f1',
                       fieldbackground='#34495e',
                       borderwidth=0)
        style.configure("History.Treeview.Heading",
                       background='#2c3e50',
                       foreground='#3498db',
                       font=('Segoe UI', 11, 'bold'))
        
        # Treeview para mostrar historial
        columns = ('N°', 'Entrada', 'Función', 'Integral')
        tree = ttk.Treeview(table_frame, 
                           columns=columns, 
                           show='headings',
                           style="History.Treeview")
        
        # Configurar columnas
        tree.heading('N°', text='#')
        tree.heading('Entrada', text='📝 Entrada')
        tree.heading('Función', text='🔍 Función f(x)')
        tree.heading('Integral', text='🧮 Integral ∫f(x)dx')
        
        tree.column('N°', width=50, anchor='center')
        tree.column('Entrada', width=200)
        tree.column('Función', width=250)
        tree.column('Integral', width=350)
        
        # Agregar datos
        for i, entry in enumerate(self.history, 1):
            tree.insert('', 'end', values=(
                f"{i}",
                entry['input'],
                str(entry['function']),
                str(entry['integral']) + ' + C'
            ))
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient='horizontal', command=tree.xview)
        tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Empaquetar tabla y scrollbars
        tree.pack(side='left', fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        
        # Frame de botones
        button_frame = tk.Frame(main_frame, bg='#2c3e50')
        button_frame.pack(pady=(20, 0))
        
        def load_selected():
            selection = tree.selection()
            if selection:
                item = tree.item(selection[0])
                entrada = item['values'][1]
                self.function_var.set(entrada)
                history_window.destroy()
                self.calculate_integral()
            else:
                messagebox.showwarning("⚠️ Selección", "Selecciona un elemento del historial")
        
        def clear_history():
            if messagebox.askyesno("🗑️ Confirmar", "¿Deseas limpiar todo el historial?"):
                self.history.clear()
                history_window.destroy()
                messagebox.showinfo("✅ Completado", "Historial limpiado correctamente")
        
        # Botones con estilo
        load_btn = tk.Button(button_frame,
                           text="🔄 Cargar Seleccionado",
                           command=load_selected,
                           font=('Segoe UI', 11, 'bold'),
                           bg='#27ae60',
                           fg='white',
                           bd=0,
                           padx=20,
                           pady=8,
                           cursor='hand2')
        load_btn.pack(side='left', padx=(0, 10))
        
        clear_btn = tk.Button(button_frame,
                            text="🗑️ Limpiar Historial",
                            command=clear_history,
                            font=('Segoe UI', 11, 'bold'),
                            bg='#e74c3c',
                            fg='white',
                            bd=0,
                            padx=20,
                            pady=8,
                            cursor='hand2')
        clear_btn.pack(side='left', padx=(0, 10))
        
        close_btn = tk.Button(button_frame,
                            text="❌ Cerrar",
                            command=history_window.destroy,
                            font=('Segoe UI', 11, 'bold'),
                            bg='#95a5a6',
                            fg='white',
                            bd=0,
                            padx=20,
                            pady=8,
                            cursor='hand2')
        close_btn.pack(side='left')

def main():
    root = tk.Tk()
    app = IntegralCalculatorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()