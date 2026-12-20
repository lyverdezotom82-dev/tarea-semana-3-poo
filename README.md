# Tarea Semana 3: Programación Tradicional vs Programación Orientada a Objetos

**Estudiante:** [ESCRIBE AQUÍ TU NOMBRE COMPLETO]
**Asignatura:** Programación Orientada a Objetos
**Carrera:** Carreras en Línea - Universidad Estatal Amazónica (UEA)

## Descripción de los programas

Para esta tarea resolví el mismo problema de dos maneras: registrar y mostrar la
información básica de una mascota (nombre, especie y edad).

### Programa 1: Programación Tradicional (`programacion_tradicional/tradicional.py`)
Está hecho solo con variables y funciones, sin clases ni objetos. La función
`registrar_mascota()` pide los datos por teclado y la función `mostrar_informacion()`
los imprime de forma ordenada. Los datos están en variables sueltas que se van
pasando de una función a otra.

Para ejecutarlo:
```
cd programacion_tradicional
python tradicional.py
```

### Programa 2: Programación Orientada a Objetos (`programacion_poo/`)
Está dividido en dos archivos:
- `mascota.py`: contiene la clase `Mascota` con los atributos `nombre`, `especie`
  y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: crea dos objetos de la clase `Mascota` y ejecuta sus métodos.

Para ejecutarlo:
```
cd programacion_poo
python main.py
```

## Reflexión: diferencias encontradas

Al hacer los dos programas noté que la diferencia principal está en cómo se
organiza el código. En la programación tradicional pensé primero en las acciones
(registrar y mostrar) y los datos quedaron separados, como variables que viajan
entre funciones. En cambio, en la POO pensé primero en qué es una mascota y creé
la clase `Mascota`, que junta en un solo lugar sus datos y lo que puede hacer.

Para este ejercicio tan pequeño la versión tradicional es más corta y rápida de
escribir. Sin embargo, me di cuenta de que si el sistema creciera (por ejemplo,
manejar muchas mascotas, dueños o citas veterinarias), con funciones sueltas
sería más difícil de mantener, mientras que con POO solo tendría que crear más
clases u objetos. Además, con la POO es muy fácil crear varias mascotas, porque
cada objeto guarda sus propios datos.

Mi conclusión es que no hay un paradigma perfecto: la programación tradicional
sirve para scripts simples y la POO es mejor para sistemas más grandes y de largo
plazo.
