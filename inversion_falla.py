"""
Trabajo de sismotectónica y dinámica terrestre.
Ángel Salazar Herrero

"""
# Importamos la biblioteca numpy:
    
import numpy as np

# Cargamos el archivo '.txt' con datos de observaciones en forma de array:
    
obs = np.loadtxt("datos.txt")

#%%
"""
1) Representar los datos medidos por GPS.
"""
# Importamos un módulo para representación gráfica:
    
import matplotlib.pyplot as plt

"""
 Es importante normalizar los datos para centrar los valores de velocidad en 0.
 Para ello, restamos el valor de la velocidad en el punto más céntrico
 al resto de mediciones.
"""

obs[:, 1] -= 22.9

# Una vez normalizados los datos, podemos graficarlos:

plt.plot(obs[:, 0], obs[:, 1], 'o')
plt.xlabel('Distancia a la falla (km)')
plt.ylabel('Velocidad (mm/año)')
plt.title('Perfil de velocidad de la falla normalizado')
plt.show()

#%% 
"""
2.1 - 2.2) Se pide realizar una inversión ajustada por mínimos cuadrados
           que permita obtener el mejor perfil teórico.
"""

# Importamos el módulo matemático:
    
import math as m

# Definimos una función para la ecuación de Chinnery (1961), usada por Savage y Burford (1973):
    
def cin (v0, x, xf, d):
    uy = (v0 / m.pi) * m.atan((x-xf)/d)
    return uy

# Definimos rangos para la inversión:

v0_range = np.arange(18, 51, 1)
xf_range = np.arange(-10, 11, 1)
d_range = np.arange(5, 21, 1)

# Creamos las variables que guardan los valores que minimizan el error:
    
best_v0 = None
best_xf = None
best_d = None
min_error = np.inf

"""
 Generamos tres bucles for anidados que permitan probar todos los valores de 
 v0, xf y d para encontrar los que minimizan el error cuadrático medio.
 A lo largo del proceso, se seleccionan los valores que minimizan el error
 y quedan guardados en las variables definidas previamente.
"""

for v0 in v0_range:
    for xf in xf_range:
        for d in d_range:
            error = 0
            for i in range(len(obs)):
                x_i = obs[i][0]
                y_i = obs[i][1]
                y_calc = cin(v0, x_i, xf, d)
                error += (y_calc - y_i)**2
            error = (error / len(obs))**(1/2)
            if error < min_error:
                min_error = error
                best_v0 = v0
                best_xf = xf
                best_d = d

# Podemos ahora imprimir los valores que minimizan el error cuadrático medio:

print('Ajuste de far field velocity:',best_v0,'mm/año')
print('Ajuste para posición de la falla:',best_xf,'km')
print('Ajuste de profundidad de bloqueo:',best_d,'km')

#%% 
"""
 Modificamos la notación de estos parámetros para ajustarla a la función
 definida en apartados anteriores (cin):
"""

v0=best_v0
xf=best_xf
d=best_d

"""
 Vamos a probar la bondad del ajuste. Se representa para ello la curva de 
 ajuste junto con las mediciones reales. 
 Comenzamos creando una serie de puntos en el eje x que abarque 
 el rango de profundidades en el que contamos con datos medidos.
"""
x_values = np.linspace(-110, 110, num=500)

"""
 A continuación, calculamos los valores correspondientes para el eje y,
 tomando en consideración el resultado de la inversión.
"""
uy_values = [cin(v0, x, xf, d) for x in x_values]

"""
 Solo queda elaborar la gráfica, editarla y guardarla.
"""
# Ploteamos:
    
plt.plot(x_values, uy_values)

# Edición de la gráfica:
 # Las gráficas serán nombradas de la 'a' a la 'd'. La etiqueta del eje x
 # se mostrará únicamente en la gráfica inferior por cuestiones de formato.
 
plt.text(0.05, 0.95, 'a', transform=plt.gca().transAxes,
         size=20, weight='bold', va='top', ha='left')
plt.xticks(visible=False)
plt.ylabel('Velocidad (mm/año)')

# La siguiente línea de código es para representar el punto de cada medición.
 
plt.scatter([p[0] for p in obs], [p[1] for p in obs])

# Por último representamos el gráfico:
    
plt.show()

#%% 
"""
2.3) Modificar profundidad de bloqueo:
"""

# Probamos con un bloqueo a 5km

d=5

# Volvemos a calcular los valores de y:

uy_values5 = [cin(v0, x, xf, d) for x in x_values]

# Ploteamos:
    
plt.plot(x_values, uy_values5)
plt.text(0.05, 0.95, 'b', transform=plt.gca().transAxes,
         size=20, weight='bold', va='top', ha='left')
plt.ylabel('Velocidad (mm/año)')
plt.xticks(visible=False)
plt.scatter([p[0] for p in obs], [p[1] for p in obs])
plt.show()

# Bloqueo a 10km:

d=10

# Calculamos valores de y:

uy_values10 = [cin(v0, x, xf, d) for x in x_values]

# Ploteamos:
    
plt.plot(x_values, uy_values10)
plt.text(0.05, 0.95, 'c', transform=plt.gca().transAxes,
         size=20, weight='bold', va='top', ha='left')
plt.ylabel('Velocidad (mm/año)')
plt.xticks(visible=False)
plt.scatter([p[0] for p in obs], [p[1] for p in obs])
plt.show()

# Bloqueo a 25km:

d=25

# Calculamos valores de y:

uy_values25 = [cin(v0, x, xf, d) for x in x_values]

# Ploteamos:
# # titulamos el eje 'x' por ser la gráfica más inferior.

plt.plot(x_values, uy_values25)
plt.text(0.05, 0.95, 'd', transform=plt.gca().transAxes,
         size=20, weight='bold', va='top', ha='left')
plt.xlabel('Distancia a la falla (km)')
plt.ylabel('Velocidad (mm/año)')
plt.scatter([p[0] for p in obs], [p[1] for p in obs])
plt.show()

#%%
"""
Figura resumen: mejor ajuste junto a las observaciones (se guarda como ajuste.png).
"""
uy_best = [cin(best_v0, x, best_xf, best_d) for x in x_values]

plt.figure()
plt.plot(x_values, uy_best, color='C1', label='Mejor ajuste: V0 = %d mm/año, xf = %d km, D = %d km'
         % (best_v0, best_xf, best_d))
plt.scatter(obs[:, 0], obs[:, 1], label='Observaciones GPS')
plt.xlabel('Distancia a la falla (km)')
plt.ylabel('Velocidad (mm/año)')
plt.legend(loc='upper left', fontsize=8)
plt.savefig('ajuste.png', dpi=150, bbox_inches='tight')
plt.show()
