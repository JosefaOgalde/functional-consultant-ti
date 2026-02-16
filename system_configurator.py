"""
Configurador de Sistemas
Parametrización y configuración de sistemas ERP, CRM y plataformas
"""

import json
import logging
from datetime import datetime
from typing import Dict, List

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class SystemConfigurator:
    """Configura y parametriza sistemas ERP, CRM y plataformas"""
    
    def generate_system_configuration(self, system_type: str, parameters: Dict) -> Dict:
        """
        Genera configuración/parametrización de sistema
        
        Args:
            system_type: Tipo de sistema (ERP, CRM, SAP, SuccessFactors, Oracle, etc.)
            parameters: Parámetros de configuración
            
        Returns:
            Configuración del sistema completa
        """
        logger.info(f"Generando configuración para sistema: {system_type}")
        
        configuration = {
            'sistema': system_type,
            'fecha_configuracion': datetime.now().isoformat(),
            'version': '1.0',
            'parametros': parameters,
            'descripcion': f"Configuración de {system_type} según requerimientos funcionales",
            'modulos_configurados': self._extract_modules(parameters),
            'validaciones': self._generate_validations(parameters),
            'valores_por_defecto': self._extract_default_values(parameters),
            'roles_y_permisos': self._generate_roles_permissions(parameters),
            'workflows': self._generate_workflows(parameters),
            'notas_implementacion': self._generate_implementation_notes(system_type, parameters)
        }
        
        return configuration
    
    def create_parameter_documentation(self, configuration: Dict) -> Dict:
        """
        Crea documentación de parámetros del sistema
        
        Args:
            configuration: Configuración del sistema
            
        Returns:
            Documentación de parámetros
        """
        doc = {
            'sistema': configuration['sistema'],
            'fecha_documentacion': datetime.now().isoformat(),
            'parametros_documentados': [],
            'tabla_parametros': []
        }
        
        for key, value in configuration['parametros'].items():
            param_doc = {
                'parametro': key,
                'valor': value,
                'tipo': type(value).__name__,
                'descripcion': f"Parámetro de configuración: {key}",
                'modulo': self._identify_module(key),
                'editable': True,
                'requerido': True
            }
            doc['parametros_documentados'].append(param_doc)
            doc['tabla_parametros'].append({
                'Parámetro': key,
                'Valor': str(value),
                'Tipo': type(value).__name__,
                'Módulo': self._identify_module(key)
            })
        
        return doc
    
    def _extract_modules(self, parameters: Dict) -> List[str]:
        """Extrae módulos configurados"""
        modules = set()
        for key in parameters.keys():
            module = self._identify_module(key)
            if module:
                modules.add(module)
        return sorted(list(modules))
    
    def _generate_validations(self, parameters: Dict) -> List[Dict]:
        """Genera validaciones para parámetros"""
        validations = []
        for key, value in parameters.items():
            validation = {
                'parametro': key,
                'tipo_validacion': self._get_validation_type(value),
                'regla': self._get_validation_rule(value),
                'mensaje_error': f"El valor de {key} no es válido"
            }
            validations.append(validation)
        return validations
    
    def _extract_default_values(self, parameters: Dict) -> Dict:
        """Extrae valores por defecto"""
        defaults = {}
        for key, value in parameters.items():
            if value is not None:
                defaults[key] = value
        return defaults
    
    def _generate_roles_permissions(self, parameters: Dict) -> List[Dict]:
        """Genera roles y permisos basados en parámetros"""
        roles = []
        if 'roles' in parameters:
            for role in parameters['roles']:
                roles.append({
                    'rol': role,
                    'permisos': parameters.get(f'permisos_{role}', ['lectura', 'escritura']),
                    'modulos_acceso': parameters.get(f'modulos_{role}', ['General'])
                })
        else:
            # Roles por defecto
            roles = [
                {
                    'rol': 'Administrador',
                    'permisos': ['lectura', 'escritura', 'configuracion', 'eliminacion'],
                    'modulos_acceso': ['Todos']
                },
                {
                    'rol': 'Usuario',
                    'permisos': ['lectura', 'escritura'],
                    'modulos_acceso': ['General']
                }
            ]
        return roles
    
    def _generate_workflows(self, parameters: Dict) -> List[Dict]:
        """Genera workflows de aprobación"""
        workflows = []
        if 'workflows' in parameters:
            workflows = parameters['workflows']
        else:
            workflows = [{
                'nombre': 'Workflow de Aprobación',
                'pasos': ['Creación', 'Revisión', 'Aprobación', 'Finalización'],
                'activo': True
            }]
        return workflows
    
    def _generate_implementation_notes(self, system_type: str, parameters: Dict) -> List[str]:
        """Genera notas de implementación"""
        notes = [
            f"Configuración para sistema {system_type}",
            "Validar todos los parámetros antes de aplicar en producción",
            "Realizar pruebas en ambiente de desarrollo primero",
            "Documentar cualquier cambio adicional realizado",
            "Capacitar a usuarios finales sobre nuevas configuraciones"
        ]
        return notes
    
    def _identify_module(self, parameter_key: str) -> str:
        """Identifica el módulo basado en el nombre del parámetro"""
        key_lower = parameter_key.lower()
        if 'usuario' in key_lower or 'user' in key_lower:
            return 'Usuarios'
        elif 'workflow' in key_lower or 'flujo' in key_lower:
            return 'Workflow'
        elif 'notificacion' in key_lower or 'notification' in key_lower:
            return 'Notificaciones'
        elif 'seguridad' in key_lower or 'security' in key_lower:
            return 'Seguridad'
        elif 'reporte' in key_lower or 'report' in key_lower:
            return 'Reportes'
        else:
            return 'General'
    
    def _get_validation_type(self, value) -> str:
        """Obtiene el tipo de validación según el valor"""
        if isinstance(value, bool):
            return 'Booleano'
        elif isinstance(value, int):
            return 'Numérico'
        elif isinstance(value, str):
            return 'Texto'
        elif isinstance(value, list):
            return 'Lista'
        else:
            return 'Otro'
    
    def _get_validation_rule(self, value) -> str:
        """Obtiene la regla de validación"""
        if isinstance(value, bool):
            return 'Debe ser verdadero o falso'
        elif isinstance(value, int):
            return f'Debe ser un número entero (valor actual: {value})'
        elif isinstance(value, str):
            return f'Debe ser texto (máximo {len(value)} caracteres)'
        elif isinstance(value, list):
            return f'Debe ser una lista con {len(value)} elementos'
        else:
            return 'Validación según tipo de dato'


def main():
    """Ejemplo de configuración de sistema"""
    configurator = SystemConfigurator()
    
    # Ejemplo: Configuración de sistema ERP
    erp_parameters = {
        'tiempo_maximo_proceso': 24,
        'notificaciones_habilitadas': True,
        'workflow_activo': True,
        'auto_asignacion': True,
        'categorias_disponibles': ['Solicitud', 'Aprobación', 'Rechazo', 'Consulta'],
        'roles': ['Administrador', 'Usuario', 'Aprobador'],
        'permisos_Administrador': ['lectura', 'escritura', 'configuracion', 'eliminacion'],
        'permisos_Usuario': ['lectura', 'escritura'],
        'modulos_Administrador': ['Todos'],
        'modulos_Usuario': ['Solicitudes', 'Consultas'],
        'workflows': [
            {
                'nombre': 'Aprobación de Solicitudes',
                'pasos': ['Creación', 'Revisión', 'Aprobación', 'Finalización'],
                'activo': True
            }
        ]
    }
    
    erp_config = configurator.generate_system_configuration('Sistema ERP', erp_parameters)
    param_doc = configurator.create_parameter_documentation(erp_config)
    
    # Guardar configuración
    output = {
        'configuracion_sistema': erp_config,
        'documentacion_parametros': param_doc
    }
    
    with open('system_configuration.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    
    print("\n" + "="*60)
    print("CONFIGURACIÓN DE SISTEMA GENERADA")
    print("="*60)
    print(f"Sistema: {erp_config['sistema']}")
    print(f"Módulos configurados: {', '.join(erp_config['modulos_configurados'])}")
    print(f"Total de parámetros: {len(erp_config['parametros'])}")
    print(f"Roles configurados: {len(erp_config['roles_y_permisos'])}")
    print(f"Workflows: {len(erp_config['workflows'])}")
    print(f"\nArchivo generado: system_configuration.json")
    print("="*60)


if __name__ == '__main__':
    main()
