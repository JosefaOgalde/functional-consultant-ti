# Consultor Funcional de TI - Análisis y Documentación

Sistema completo de consultoría funcional que incluye análisis de procesos de negocio, levantamiento de requerimientos, documentación funcional, parametrización de sistemas ERP/CRM, y generación de manuales de usuario e instructivos.

## Descripción

Este proyecto implementa un sistema completo de consultoría funcional que:
- Analiza procesos de negocio y levanta requerimientos funcionales y no funcionales
- Genera documentación funcional completa (instructivos, manuales, flujos de proceso)
- Parametriza y configura sistemas (ERP, CRM, SAP, SuccessFactors, Oracle)
- Crea flujos de proceso documentados (compatible con Lucidchart, Draw.io, Confluence)
- Genera manuales de usuario e instructivos paso a paso
- Documenta casos de uso y requerimientos

Desarrollado para demostrar competencias en consultoría funcional, análisis de procesos de negocio, documentación funcional y parametrización de sistemas.

## Tecnologías

- Python 3.8+
- JSON - para documentación estructurada
- Compatible con herramientas: Lucidchart, Draw.io, Confluence

## Estructura del Proyecto

```
functional-consultant-ti/
│
├── process_analyzer.py          # Analizador de procesos de negocio
├── documentation_generator.py   # Generador de documentación funcional
├── system_configurator.py        # Configurador de sistemas ERP/CRM
├── requirements.txt              # Dependencias
└── README.md                    # Documentación
```

## Instalación

```bash
# Clonar repositorio
git clone https://github.com/JosefaOgalde/functional-consultant-ti.git
cd functional-consultant-ti

# Instalar dependencias
pip install -r requirements.txt
```

## Uso

### Análisis de Procesos de Negocio

```bash
python process_analyzer.py
```

Esto generará:
- Análisis completo del proceso
- Identificación de stakeholders y sistemas involucrados
- Requerimientos funcionales y no funcionales
- Puntos críticos del proceso
- Archivo: `process_analysis.json`

### Generación de Documentación Funcional

```bash
python documentation_generator.py
```

Esto generará:
- Documentación funcional completa
- Flujos de proceso (compatible con Lucidchart/Draw.io)
- Casos de uso detallados
- Manuales de usuario e instructivos
- Archivo: `functional_documentation.json`

### Parametrización de Sistemas

```bash
python system_configurator.py
```

Esto generará:
- Configuración de sistemas ERP/CRM
- Documentación de parámetros
- Roles y permisos
- Workflows de aprobación
- Archivo: `system_configuration.json`

## Funcionalidades

### Análisis de Procesos
- Levantamiento de requerimientos funcionales y no funcionales
- Identificación de stakeholders y sistemas involucrados
- Análisis de puntos críticos del proceso
- Documentación estructurada de procesos

### Documentación Funcional
- Instructivos paso a paso
- Manuales de usuario completos
- Flujos de proceso (compatible con Lucidchart/Draw.io/Confluence)
- Casos de uso detallados
- Requerimientos funcionales y no funcionales

### Parametrización de Sistemas
- Configuración de sistemas ERP, CRM y plataformas
- Compatible con SAP, SuccessFactors, Oracle y similares
- Validaciones y valores por defecto
- Documentación de parámetros
- Roles y permisos
- Workflows de aprobación

## Competencias Demostradas

Este proyecto demuestra competencias en:
- **Análisis de procesos de negocio** - Levantamiento de requerimientos
- **Documentación funcional** - Instructivos, manuales, flujos de proceso
- **Parametrización de sistemas** - Configuración de ERP/CRM
- **Herramientas de documentación** - Compatible con Lucidchart, Draw.io, Confluence
- **Análisis funcional** - Casos de uso, requerimientos
- **Soporte funcional** - Capacitación y documentación para usuarios

## Ejemplo de Salida

Los archivos JSON generados contienen:
- Análisis estructurado de procesos
- Documentación funcional completa
- Configuraciones de sistemas
- Flujos de proceso documentados
- Manuales e instructivos

Estos archivos pueden ser:
- Importados en herramientas de documentación (Confluence)
- Usados para crear diagramas (Lucidchart, Draw.io)
- Convertidos a formatos de documentación (Word, PDF)
- Utilizados como base para implementación de sistemas

## Autor

Josefa Ogalde - Ingeniera en Informática

---

*Proyecto desarrollado para demostrar competencias en consultoría funcional, análisis de procesos y parametrización de sistemas.*
