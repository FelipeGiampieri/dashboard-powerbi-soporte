# Dashboard Ejecutivo en Power BI — Soporte Técnico

Dashboard ejecutivo interactivo desarrollado en Power BI para el análisis de
indicadores operativos de un servicio de soporte técnico con 5 sedes. El proyecto
cubre el flujo completo: desde el procesamiento de datos en Python hasta la
visualización interactiva en Power BI con medidas DAX y semáforos de estado.

## Objetivo

Construir un tablero que permita a la gerencia identificar rápidamente el
rendimiento de cada sede, detectar cuellos de botella en los tiempos de respuesta
y monitorear la evolución de la operación a lo largo del año.

## Flujo de trabajo

El proyecto combina dos herramientas, cada una en lo que mejor hace:

1. **Python (Pandas):** limpieza y preparación de los datos crudos (eliminación de
   duplicados, normalización de texto, unificación de fechas, corrección de valores
   fuera de rango).
2. **Power BI:** modelado con medidas DAX, visualización interactiva y diseño del
   dashboard ejecutivo.

## Medidas DAX desarrolladas

**Tasa de Resolución** — porcentaje de tickets resueltos sobre recibidos:
```
Tasa de Resolucion = DIVIDE(SUM(tickets[tickets_resueltos]), SUM(tickets[tickets_recibidos])) * 100
```

**Color Semáforo** — asigna color según umbrales de rendimiento:
```
Color Semaforo = IF([Tasa de Resolucion] >= 90, "#2ECC71",
                 IF([Tasa de Resolucion] >= 75, "#F39C12", "#E74C3C"))
```

## Componentes del dashboard

- **Tasa de resolución por sede** con semáforos visuales (verde ≥90%, amarillo
  75-89%, rojo <75%) mediante formato condicional.
- **Tiempo promedio de respuesta por tipo de ticket** (barras horizontales).
- **Distribución de satisfacción del cliente** (recuento por puntaje 1-5).
- **Evolución mensual** de tickets recibidos vs resueltos (líneas).
- **Filtros interactivos** (segmentaciones) por tipo de ticket, sede y fecha.

## Hallazgos clave

- Ninguna sede alcanza el umbral verde de resolución (90%); la mejor es Sede Centro.
- Sede Sur y Sede Este están en zona crítica (rojo), con las tasas más bajas.
- Los tiempos de respuesta son similares entre tipos de ticket (7-8 hs), siendo
  Software el más lento y Reclamos el más rápido.
- La mayoría de los clientes puntúa la satisfacción en 4 y 5.
- Cada mes se reciben más tickets de los que se resuelven, generando acumulación
  de trabajo pendiente.

## Nota técnica: manejo de formato regional

Durante el desarrollo se resolvió un problema común al integrar datos entre
herramientas: el CSV usaba punto como separador decimal, mientras que Power BI
en configuración regional en español espera coma. Los datos se re-exportaron
desde Python con formato regional compatible (`decimal=","`, `sep=";"`),
garantizando la lectura correcta de los valores decimales.

## Dashboard

![Dashboard Power BI](dashboard_powerbi.png)

## Técnicas aplicadas

- **Power BI:** medidas DAX, formato condicional, segmentaciones (slicers),
  jerarquías de fecha, diseño de dashboard ejecutivo
- **Python (Pandas):** limpieza y preparación de datos
- **Modelado de datos:** agregaciones (promedio, recuento, suma) según el KPI

## Archivos

```
├── dashboard-soporte.pbix       # Archivo de Power BI
├── tickets_limpios_es.csv       # Datos procesados (formato regional ES)
├── dashboard_powerbi.png        # Captura del dashboard
└── README.md
```
