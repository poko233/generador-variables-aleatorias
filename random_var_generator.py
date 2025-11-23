"""
GENERADOR DE VARIABLES ALEATORIAS
Simulación de Sistemas - UMSS
Estudiante: Terrazas Corrales Víctor Manuel
Docente: Henrry Frank Villarroel Tapia
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import random

class GeneradorVariablesAleatorias:
    
    def __init__(self):
        self.samples = []
        self.steps = []
        
    # ==================== MÉTODO DE LA TRANSFORMADA INVERSA (MTI) ====================
    def metodo_transformada_inversa(self, distribucion, n_samples, **params):
        """
        Implementa el Método de la Transformada Inversa siguiendo los 5 pasos del informe
        """
        self.samples = []
        self.steps = []
        
        print("\n" + "="*80)
        print("MÉTODO DE LA TRANSFORMADA INVERSA (MTI)")
        print("="*80)
        
        if distribucion == 'exponencial':
            lam = params.get('lam', 2)
            
            self.steps.append("PASO 1: Contar con la función de probabilidad f(x)")
            print(f"\nPASO 1: f(x) = λe^(-λx) con λ = {lam}")
            
            self.steps.append("PASO 2: Calcular la función acumulada F(x)")
            print("PASO 2: F(x) = 1 - e^(-λx)")
            
            self.steps.append("PASO 3: Igualar F(x) = R")
            print("PASO 3: 1 - e^(-λx) = R")
            
            self.steps.append("PASO 4: Aplicar la función inversa F^(-1)")
            print("PASO 4: Despejando → x = -ln(1-R)/λ")
            
            self.steps.append("PASO 5: Generar la variable")
            print(f"PASO 5: Generando {n_samples} muestras...")
            
            for i in range(n_samples):
                R = random.random()
                x = -np.log(1 - R) / lam
                self.samples.append(x)
                
                if i < 5:  # Mostrar las primeras 5 generaciones
                    print(f"  Muestra {i+1}: R = {R:.4f} → X = {x:.4f}")
            
        elif distribucion == 'uniforme':
            a = params.get('a', 0)
            b = params.get('b', 1)
            
            self.steps.append("PASO 1: Contar con la función de probabilidad f(x)")
            print(f"\nPASO 1: f(x) = 1/(b-a) para x ∈ [{a}, {b}]")
            
            self.steps.append("PASO 2: Calcular la función acumulada F(x)")
            print("PASO 2: F(x) = (x-a)/(b-a)")
            
            self.steps.append("PASO 3: Igualar F(x) = R")
            print("PASO 3: (x-a)/(b-a) = R")
            
            self.steps.append("PASO 4: Aplicar la función inversa F^(-1)")
            print("PASO 4: Despejando → x = a + (b-a)R")
            
            self.steps.append("PASO 5: Generar la variable")
            print(f"PASO 5: Generando {n_samples} muestras...")
            
            for i in range(n_samples):
                R = random.random()
                x = a + (b - a) * R
                self.samples.append(x)
                
                if i < 5:
                    print(f"  Muestra {i+1}: R = {R:.4f} → X = {x:.4f}")
        
        return self.samples
    
    # ==================== MÉTODO DE RECHAZO-ACEPTACIÓN (A-R) ====================
    def metodo_rechazo_aceptacion(self, distribucion, n_samples, **params):
        """
        Implementa el Método de Rechazo-Aceptación siguiendo los 5 pasos del informe
        """
        self.samples = []
        self.steps = []
        total_intentos = 0
        aceptados = 0
        
        print("\n" + "="*80)
        print("MÉTODO DE RECHAZO-ACEPTACIÓN (A-R)")
        print("="*80)
        
        a = params.get('a', 0)
        b = params.get('b', 1)
        
        # Definir función de densidad
        def f(x):
            if distribucion == 'triangular':
                mid = (a + b) / 2
                if x <= mid:
                    return 2 * (x - a) / ((b - a) * (mid - a))
                else:
                    return 2 * (b - x) / ((b - a) * (b - mid))
            else:  # Beta simplificada
                return 6 * x * (1 - x)
        
        # Calcular fmax
        x_test = np.linspace(a, b, 1000)
        fmax = max([f(x) for x in x_test])
        C = fmax
        
        print("\nPASO 1: Generar 2 números aleatorios R1, R2")
        print("PASO 2: Determinar x = a + (b-a)R1")
        print("PASO 3: Definir f(x) en términos de x uniforme")
        print(f"PASO 4: Establecer relación de aceptación: R2 ≤ f(x)/C con C = {C:.4f}")
        print("PASO 5: Si se cumple → aceptar, si no → rechazar y repetir")
        print(f"\nGenerando {n_samples} muestras...")
        
        primeras_5 = 0
        while len(self.samples) < n_samples:
            total_intentos += 1
            
            # PASO 1: Generar R1 y R2
            R1 = random.random()
            R2 = random.random()
            
            # PASO 2: Determinar x
            x = a + (b - a) * R1
            
            # PASO 3 y 4: Evaluar f(x) y relación de aceptación
            fx = f(x)
            
            if R2 <= fx / C:
                self.samples.append(x)
                aceptados += 1
                
                if primeras_5 < 5:
                    print(f"  Intento {total_intentos}: R1={R1:.4f}, R2={R2:.4f}, x={x:.4f}, f(x)={fx:.4f} → ACEPTADO")
                    primeras_5 += 1
            else:
                if primeras_5 < 5:
                    print(f"  Intento {total_intentos}: R1={R1:.4f}, R2={R2:.4f}, x={x:.4f}, f(x)={fx:.4f} → RECHAZADO")
        
        eficiencia = (aceptados / total_intentos) * 100
        print(f"\n{'='*60}")
        print(f"Eficiencia del método: {eficiencia:.2f}%")
        print(f"Intentos totales: {total_intentos}")
        print(f"Muestras aceptadas: {aceptados}")
        print(f"Muestras rechazadas: {total_intentos - aceptados}")
        print(f"{'='*60}")
        
        return self.samples
    
    # ==================== MÉTODO DE COMPOSICIÓN (MC) ====================
    def metodo_composicion(self, n_samples):
        """
        Implementa el Método de Composición siguiendo los 7 pasos del informe
        """
        self.samples = []
        self.steps = []
        
        print("\n" + "="*80)
        print("MÉTODO DE COMPOSICIÓN (MC)")
        print("="*80)
        
        # Parámetros de composición
        lambda1 = 2.0
        lambda2 = 0.5
        p1 = 0.6
        p2 = 0.4
        
        print("\nPASO 1: Contar con f(x) y dividirla en subáreas")
        print(f"PASO 2: Definir subfunciones f1(x) = Exp(λ={lambda1}) y f2(x) = Exp(λ={lambda2})")
        print(f"PASO 3: Reexpresar f(x) = {p1}*f1(x) + {p2}*f2(x)")
        print("PASO 4: Generar R1 y R2")
        print(f"PASO 5: Probabilidades acumuladas: P1 = {p1}, P2 = {p1+p2}")
        print(f"PASO 6: Si R1 < {p1} → seleccionar f1(x), sino → seleccionar f2(x)")
        print("PASO 7: Aplicar MTI sobre la subfunción seleccionada")
        print(f"\nGenerando {n_samples} muestras...")
        
        seleccion_f1 = 0
        seleccion_f2 = 0
        
        for i in range(n_samples):
            # PASO 4: Generar R1 y R2
            R1 = random.random()
            R2 = random.random()
            
            # PASO 6: Seleccionar subfunción
            if R1 < p1:
                # PASO 7: Aplicar MTI sobre f1 (Exponencial con lambda1)
                x = -np.log(1 - R2) / lambda1
                seleccion_f1 += 1
                subfuncion = "f1"
            else:
                # PASO 7: Aplicar MTI sobre f2 (Exponencial con lambda2)
                x = -np.log(1 - R2) / lambda2
                seleccion_f2 += 1
                subfuncion = "f2"
            
            self.samples.append(x)
            
            if i < 5:
                print(f"  Muestra {i+1}: R1={R1:.4f} → {subfuncion}, R2={R2:.4f} → X={x:.4f}")
        
        print(f"\n{'='*60}")
        print(f"Subfunción f1 seleccionada: {seleccion_f1} veces ({seleccion_f1/n_samples*100:.1f}%)")
        print(f"Subfunción f2 seleccionada: {seleccion_f2} veces ({seleccion_f2/n_samples*100:.1f}%)")
        print(f"{'='*60}")
        
        return self.samples
    
    # ==================== ANÁLISIS ESTADÍSTICO ====================
    def analizar_resultados(self):
        """
        Calcula estadísticas descriptivas de las muestras generadas
        """
        if not self.samples:
            print("No hay muestras para analizar")
            return
        
        samples_array = np.array(self.samples)
        
        print("\n" + "="*80)
        print("ANÁLISIS ESTADÍSTICO DE LAS MUESTRAS GENERADAS")
        print("="*80)
        
        print(f"\nNúmero de muestras: {len(self.samples)}")
        print(f"Media (μ):          {np.mean(samples_array):.6f}")
        print(f"Mediana:            {np.median(samples_array):.6f}")
        print(f"Desv. Estándar (σ): {np.std(samples_array):.6f}")
        print(f"Varianza (σ²):      {np.var(samples_array):.6f}")
        print(f"Mínimo:             {np.min(samples_array):.6f}")
        print(f"Máximo:             {np.max(samples_array):.6f}")
        print(f"Rango:              {np.max(samples_array) - np.min(samples_array):.6f}")
        
        # Percentiles
        print(f"\nPercentiles:")
        print(f"  25% (Q1): {np.percentile(samples_array, 25):.6f}")
        print(f"  50% (Q2): {np.percentile(samples_array, 50):.6f}")
        print(f"  75% (Q3): {np.percentile(samples_array, 75):.6f}")
        
        return {
            'mean': np.mean(samples_array),
            'median': np.median(samples_array),
            'std': np.std(samples_array),
            'var': np.var(samples_array),
            'min': np.min(samples_array),
            'max': np.max(samples_array)
        }
    
    # ==================== VISUALIZACIÓN ====================
    def visualizar(self, titulo="Distribución de Variables Aleatorias"):
        """
        Crea gráficos de histograma, densidad y Q-Q plot
        """
        if not self.samples:
            print("No hay muestras para visualizar")
            return
        
        samples_array = np.array(self.samples)
        
        # Crear figura con subplots
        fig = plt.figure(figsize=(15, 10))
        gs = GridSpec(3, 2, figure=fig, hspace=0.3, wspace=0.3)
        
        # 1. Histograma con curva de densidad
        ax1 = fig.add_subplot(gs[0, :])
        n, bins, patches = ax1.hist(samples_array, bins=50, density=True, 
                                     alpha=0.7, color='steelblue', edgecolor='black')
        ax1.set_xlabel('Valor', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Densidad', fontsize=12, fontweight='bold')
        ax1.set_title(f'{titulo}\nHistograma y Densidad Empírica', 
                      fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        
        # Agregar línea de densidad suavizada
        from scipy import stats
        density = stats.gaussian_kde(samples_array)
        x_range = np.linspace(samples_array.min(), samples_array.max(), 200)
        ax1.plot(x_range, density(x_range), 'r-', linewidth=2, label='Densidad Empírica')
        ax1.legend()
        
        # 2. Box plot
        ax2 = fig.add_subplot(gs[1, 0])
        bp = ax2.boxplot(samples_array, vert=True, patch_artist=True)
        bp['boxes'][0].set_facecolor('lightblue')
        bp['boxes'][0].set_edgecolor('darkblue')
        bp['medians'][0].set_color('red')
        bp['medians'][0].set_linewidth(2)
        ax2.set_ylabel('Valor', fontsize=12, fontweight='bold')
        ax2.set_title('Diagrama de Caja (Box Plot)', fontsize=12, fontweight='bold')
        ax2.grid(True, alpha=0.3, axis='y')
        
        # 3. Q-Q Plot
        ax3 = fig.add_subplot(gs[1, 1])
        stats.probplot(samples_array, dist="norm", plot=ax3)
        ax3.set_title('Q-Q Plot (vs. Normal)', fontsize=12, fontweight='bold')
        ax3.grid(True, alpha=0.3)
        
        # 4. Serie temporal de muestras
        ax4 = fig.add_subplot(gs[2, 0])
        ax4.plot(range(len(self.samples)), self.samples, 'o-', 
                markersize=2, linewidth=0.5, alpha=0.6, color='darkgreen')
        ax4.set_xlabel('Índice de muestra', fontsize=12, fontweight='bold')
        ax4.set_ylabel('Valor', fontsize=12, fontweight='bold')
        ax4.set_title('Serie Temporal de Muestras', fontsize=12, fontweight='bold')
        ax4.grid(True, alpha=0.3)
        
        # 5. Función de distribución empírica acumulada
        ax5 = fig.add_subplot(gs[2, 1])
        sorted_samples = np.sort(samples_array)
        ecdf = np.arange(1, len(sorted_samples) + 1) / len(sorted_samples)
        ax5.plot(sorted_samples, ecdf, linewidth=2, color='purple')
        ax5.set_xlabel('Valor', fontsize=12, fontweight='bold')
        ax5.set_ylabel('Probabilidad Acumulada', fontsize=12, fontweight='bold')
        ax5.set_title('Función de Distribución Empírica (ECDF)', 
                      fontsize=12, fontweight='bold')
        ax5.grid(True, alpha=0.3)
        
        plt.suptitle('Análisis Completo de Variables Aleatorias Generadas', 
                     fontsize=16, fontweight='bold', y=0.995)
        
        plt.show()

# ==================== FUNCIÓN PRINCIPAL (MENÚ INTERACTIVO) ====================
def main():
    print("="*80)
    print(" "*20 + "GENERADOR DE VARIABLES ALEATORIAS")
    print(" "*25 + "Simulación de Sistemas - UMSS")
    print("="*80)
    print("\nEstudiante: Terrazas Corrales Víctor Manuel")
    print("Docente: Henrry Frank Villarroel Tapia")
    print("="*80)
    
    generador = GeneradorVariablesAleatorias()
    
    while True:
        print("\n" + "="*80)
        print("MENÚ PRINCIPAL")
        print("="*80)
        print("1. Método de la Transformada Inversa (MTI)")
        print("2. Método de Rechazo-Aceptación (A-R)")
        print("3. Método de Composición (MC)")
        print("4. Salir")
        print("="*80)
        
        opcion = input("\nSeleccione un método (1-4): ").strip()
        
        if opcion == '4':
            print("\n¡Gracias por usar el programa!")
            break
        
        if opcion not in ['1', '2', '3']:
            print("❌ Opción inválida. Intente nuevamente.")
            continue
        
        # Solicitar número de muestras
        try:
            n_samples = int(input("Número de muestras a generar (100-10000): "))
            if n_samples < 100 or n_samples > 10000:
                print("❌ El número debe estar entre 100 y 10000")
                continue
        except ValueError:
            print("❌ Debe ingresar un número entero")
            continue
        
        # MÉTODO 1: TRANSFORMADA INVERSA
        if opcion == '1':
            print("\nDistribuciones disponibles:")
            print("1. Exponencial")
            print("2. Uniforme")
            dist_opcion = input("Seleccione distribución (1-2): ").strip()
            
            if dist_opcion == '1':
                try:
                    lam = float(input("Ingrese λ (lambda) [default=2]: ") or "2")
                    generador.metodo_transformada_inversa('exponencial', n_samples, lam=lam)
                except ValueError:
                    print("❌ Valor inválido. Usando λ=2")
                    generador.metodo_transformada_inversa('exponencial', n_samples, lam=2)
                    
            elif dist_opcion == '2':
                try:
                    a = float(input("Ingrese a (mínimo) [default=0]: ") or "0")
                    b = float(input("Ingrese b (máximo) [default=1]: ") or "1")
                    if a >= b:
                        print("❌ a debe ser menor que b. Usando a=0, b=1")
                        a, b = 0, 1
                    generador.metodo_transformada_inversa('uniforme', n_samples, a=a, b=b)
                except ValueError:
                    print("❌ Valores inválidos. Usando a=0, b=1")
                    generador.metodo_transformada_inversa('uniforme', n_samples, a=0, b=1)
        
        # MÉTODO 2: RECHAZO-ACEPTACIÓN
        elif opcion == '2':
            print("\nDistribuciones disponibles:")
            print("1. Triangular")
            print("2. Beta simplificada")
            dist_opcion = input("Seleccione distribución (1-2): ").strip()
            
            try:
                a = float(input("Ingrese a (mínimo) [default=0]: ") or "0")
                b = float(input("Ingrese b (máximo) [default=1]: ") or "1")
                if a >= b:
                    print("❌ a debe ser menor que b. Usando a=0, b=1")
                    a, b = 0, 1
                    
                if dist_opcion == '1':
                    generador.metodo_rechazo_aceptacion('triangular', n_samples, a=a, b=b)
                else:
                    generador.metodo_rechazo_aceptacion('beta', n_samples, a=a, b=b)
            except ValueError:
                print("❌ Valores inválidos. Usando a=0, b=1")
                generador.metodo_rechazo_aceptacion('triangular', n_samples, a=0, b=1)
        
        # MÉTODO 3: COMPOSICIÓN
        elif opcion == '3':
            print("\nGenerando composición de dos exponenciales...")
            generador.metodo_composicion(n_samples)
        
        # Análisis y visualización
        input("\nPresione ENTER para ver el análisis estadístico...")
        stats = generador.analizar_resultados()
        
        input("\nPresione ENTER para ver las gráficas...")
        metodos = {
            '1': 'Método de la Transformada Inversa (MTI)',
            '2': 'Método de Rechazo-Aceptación (A-R)',
            '3': 'Método de Composición (MC)'
        }
        generador.visualizar(titulo=metodos.get(opcion, ''))
        
        continuar = input("\n¿Desea generar más muestras? (s/n): ").strip().lower()
        if continuar != 's':
            print("\n¡Gracias por usar el programa!")
            break

if __name__ == "__main__":
    main()