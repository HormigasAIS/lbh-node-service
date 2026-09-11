# HormigasAIS — Componentes comerciales relacionados

## Resumen
HormigasAIS es un proyecto de infraestructura de computación en el borde (edge computing) que explora la coordinación de nodos mediante el protocolo LBH. Este documento describe los componentes del ecosistema que tienen, o podrían tener, un modelo de uso comercial. Ningún dato de rendimiento, costo o disponibilidad aquí descrito ha sido validado por un tercero independiente.

## Principios de la capa de infraestructura
* Los nodos operan sin depender de proveedores de nube centralizados.
* Los datos se procesan localmente en el borde (Android/Termux).
* La resiliencia de los clústeres A16/A20 no ha sido medida mediante pruebas de carga o disponibilidad reproducibles; cualquier afirmación de alta disponibilidad debe entenderse como objetivo de diseño, no como métrica medida.

## Componentes con modelo de uso comercial

### LBH Image Validator
* **Categoría:** certificación de activos digitales (PNG/JPG).
* **Repositorio:** [github.com/HormigasAIS/lbh-image-validator](https://github.com/HormigasAIS/lbh-image-validator)
* **Arquitectura declarada:** el Nodo A16 actúa como punto de registro; interfaz REST en el puerto 9100 (uso local/experimental, no verificado como expuesto públicamente).
* **Estado:** en desarrollo (v0.1). Disponibilidad y funcionamiento en producción no verificados externamente.
* **Modelo de uso:** en definición. Cualquier esquema de licenciamiento (individual o por volumen) debe consultarse directamente con el proyecto antes de asumir su existencia.

## Comparaciones de costo
No se incluyen comparaciones de costo frente a proveedores de nube u otros sistemas sin una metodología pública y reproducible que las respalde. Cualquier cifra de este tipo publicada anteriormente en este documento debe considerarse retirada hasta contar con esa metodología.

## Visión
El proyecto explora la posibilidad de que los nodos de la red alojen servicios adicionales en el futuro. Esto es una dirección de exploración, no un compromiso de producto ni una hoja de ruta comprometida.
