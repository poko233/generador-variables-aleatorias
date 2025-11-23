# 🎲 Generador de Variables Aleatorias

**Simulación de Sistemas - Universidad Mayor de San Simón**

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

## 📋 Descripción

Implementación completa de los tres métodos principales para la generación de variables aleatorias en Python, siguiendo los fundamentos de la simulación estocástica:

- **Método de la Transformada Inversa (MTI)**
- **Método de Rechazo-Aceptación (A-R)**
- **Método de Composición (MC)**

Este proyecto fue desarrollado como parte del curso de Simulación de Sistemas de la Facultad de Ciencias y Tecnología de la UMSS.

## 🎯 Características

✅ **Implementación rigurosa** siguiendo los pasos formales de cada algoritmo  
✅ **Interfaz interactiva** en consola con menú intuitivo  
✅ **Múltiples distribuciones** soportadas (Exponencial, Uniforme, Triangular, Beta)  
✅ **Análisis estadístico completo** (media, varianza, desviación estándar, percentiles)  
✅ **Visualizaciones profesionales** con 6 tipos de gráficas  
✅ **Validación de parámetros** y manejo de errores  

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/generador-variables-aleatorias.git
cd generador-variables-aleatorias
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```


### 3. Ejecutar el programa

```bash
python generador_variables.py
```

## 🚀 Uso Rápido

### Ejemplo 1: Método de la Transformada Inversa (Exponencial)

```python
from generador_variables import GeneradorVariablesAleatorias

generador = GeneradorVariablesAleatorias()

# Generar 1000 muestras de distribución exponencial con λ=2
samples = generador.metodo_transformada_inversa('exponencial', 1000, lam=2)

# Analizar resultados
stats = generador.analizar_resultados()

# Visualizar
generador.visualizar(titulo="Distribución Exponencial")
```

### Ejemplo 2: Método de Rechazo-Aceptación (Triangular)

```python
# Generar 1000 muestras de distribución triangular en [0, 1]
samples = generador.metodo_rechazo_aceptacion('triangular', 1000, a=0, b=1)

# Ver estadísticas
generador.analizar_resultados()
```

### Ejemplo 3: Método de Composición

```python
# Generar 1000 muestras usando composición de dos exponenciales
samples = generador.metodo_composicion(1000)

# Visualizar
generador.visualizar(titulo="Método de Composición")
```

## 📊 Visualizaciones

El programa genera automáticamente 6 gráficas:

1. **Histograma** con curva de densidad empírica
2. **Box Plot** (diagrama de caja y bigotes)
3. **Q-Q Plot** para análisis de normalidad
4. **Serie Temporal** de las muestras generadas
5. **ECDF** (Función de Distribución Empírica Acumulada)
6. **Densidad Suavizada** con Kernel Gaussiano

## 🔬 Métodos Implementados

### 1. Método de la Transformada Inversa (MTI)

**Pasos del algoritmo:**
1. Contar con la función de probabilidad f(x)
2. Calcular la función acumulada F(x)
3. Igualar F(x) = R (número aleatorio uniforme)
4. Aplicar la función inversa F⁻¹
5. Generar la variable X = F⁻¹(R)

**Distribuciones soportadas:**
- Exponencial: `f(x) = λe^(-λx)`
- Uniforme: `f(x) = 1/(b-a)`

### 2. Método de Rechazo-Aceptación (A-R)

**Pasos del algoritmo:**
1. Generar dos números aleatorios R₁, R₂
2. Determinar x = a + (b-a)R₁
3. Definir f(x) en términos de x uniforme
4. Establecer relación de aceptación: R₂ ≤ f(x)/C
5. Si se cumple → aceptar, sino → rechazar y repetir

**Distribuciones soportadas:**
- Triangular
- Beta simplificada

### 3. Método de Composición (MC)

**Pasos del algoritmo:**
1. Dividir f(x) en subáreas
2. Definir subfunciones f_i(x)
3. Reexpresar f(x) = Σ p_i * f_i(x)
4. Generar R₁ y R₂
5. Establecer relación gráfica entre subfunciones
6. Usar R₁ para seleccionar una subfunción
7. Aplicar MTI o A-R sobre la subfunción seleccionada

**Implementación actual:**
- Composición de dos distribuciones exponenciales con diferentes tasas (λ₁=2, λ₂=0.5)

## 📈 Estadísticas Calculadas

Para cada conjunto de muestras generadas, se calculan:

- **Media (μ)**: Valor promedio
- **Mediana**: Valor central
- **Desviación Estándar (σ)**: Dispersión de los datos
- **Varianza (σ²)**: Cuadrado de la desviación estándar
- **Mínimo y Máximo**: Valores extremos
- **Rango**: Diferencia entre máximo y mínimo
- **Percentiles**: Q1 (25%), Q2 (50%), Q3 (75%)

## 🛠️ Requisitos del Sistema

- **Python**: 3.8 o superior
- **Sistema Operativo**: Windows, macOS, Linux
- **RAM**: 2GB mínimo (4GB recomendado)
- **Espacio en disco**: 50MB

## 📚 Dependencias

```
numpy>=1.24.0      # Computación numérica
matplotlib>=3.7.0  # Visualización de datos
scipy>=1.10.0      # Funciones estadísticas
```

## 📝 Estructura del Proyecto

```
generador-variables-aleatorias/
│
├── generador_variables.py    # Código principal
├── requirements.txt           # Dependencias
├── README.md                  # Documentación
├── LICENSE                    # Licencia MIT
├── .gitignore                # Archivos a ignorar
│
├── ejemplos/                  # Scripts de ejemplo
│   ├── ejemplo_mti.py
│   ├── ejemplo_ar.py
│   └── ejemplo_composicion.py
│
└── docs/                      # Documentación adicional
    ├── teoria.md
    └── algoritmos.md
```

## 📖 Referencias Teóricas

- Banks, J. et al. (2010). *Discrete-Event System Simulation*. Pearson.
- Law, A. M. (2015). *Simulation Modeling and Analysis*. McGraw-Hill.
- Ross, S. M. (2013). *Simulation*. Academic Press.

## 👨‍💻 Autor

**Terrazas Corrales Víctor Manuel**
- 🎓 Ingeniería de Sistemas
- 🏫 Universidad Mayor de San Simón

## 👨‍🏫 Docente

**Ing. Henrry Frank Villarroel Tapia**  
Materia: Simulación de Sistemas  
Facultad de Ciencias y Tecnología - UMSS


*Desarrollado con ❤️ para la comunidad académica*