# Introducción

Este documento presenta el presupuesto óptico de @@LINKS@@ enlaces de fibra óptica y el balance de alimentación PoE de @@SWITCHES@@ switches.

# Datos de diseño

La atenuación de cada tipo de fibra proviene de @@FIBRES_SOURCE@@, y la potencia de emisión mínima y la sensibilidad de cada transceptor, de @@TRANSCEIVERS_SOURCE@@. Se adopta una pérdida de @@CONNECTOR@@ dB por conector, de @@SPLICE@@ dB por empalme y un margen de seguridad de @@SAFETY@@ dB (@@LOSSES_SOURCE@@). El presupuesto PoE y los puertos de cada switch provienen de @@SWITCHES_SOURCE@@.

# Metodología general de cálculo

La pérdida de un enlace, su presupuesto y el margen que queda son:

$$A = L\,\alpha + n_c\,a_c + n_e\,a_e \qquad B = P_{tx,min} - S_{rx} \qquad M = B - A - M_s$$

Donde:

- $L$: longitud del enlace, en km; $\alpha$: atenuación de la fibra, en dB/km.
- $n_c$, $a_c$: cantidad de conectores y pérdida de cada uno, en dB.
- $n_e$, $a_e$: cantidad de empalmes y pérdida de cada uno, en dB.
- $P_{tx,min}$: potencia de emisión mínima del transceptor, en dBm; $S_{rx}$: sensibilidad del receptor, en dBm.
- $M_s$: margen de seguridad, en dB.

El enlace cumple si $M \geq 0$. Cada switch cumple si la suma de la potencia de sus equipos no supera su presupuesto PoE y si tiene puertos PoE para todos.

# Desarrollo del cálculo

@@LINK_TABLE@@

@@POE_TABLE@@

# Resultados

Las tablas anteriores muestran el margen de cada enlace y la reserva de cada switch.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Balance de potencia óptica de un enlace punto a punto.
- Atenuaciones, pérdidas, transceptores, switches y potencias de los equipos declarados por el proyecto, con su fuente.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son los tipos de fibra con su atenuación, los transceptores, las pérdidas por conector y empalme, el margen de seguridad, los enlaces, los switches con su presupuesto PoE y sus puertos, y los equipos alimentados con su potencia.
