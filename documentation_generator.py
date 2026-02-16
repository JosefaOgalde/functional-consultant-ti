"""
Generador de Documentación Funcional
Crea instructivos, manuales de usuario y flujos de proceso
"""

import json
import logging
from datetime import datetime
from typing import Dict, List

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class DocumentationGenerator:
    """Genera documentación funcional completa"""
    
    def create_functional_documentation(self, process_analysis: Dict) -> Dict:
        """
        Crea documentación funcional completa
        
        Args:
            process_analysis: Análisis del proceso de negocio
            
        Returns:
            Documentación funcional estructurada
        """
        logger.info(f"Generando documentación funcional para: {process_analysis['proceso']}")
        
        documentation = {
            'titulo': f"Documentación Funcional - {process_analysis['proceso']}",
            'version': '1.0',
            'fecha_creacion': datetime.now().isoformat(),
            'autor': 'Consultor Funcional de TI',
            'objetivo': f"Documentar el proceso de {process_analysis['proceso']} para implementación en sistema",
            'alcance': 'Proceso completo desde inicio hasta fin',
            'proceso': process_analysis,
            'flujo_proceso': self._create_process_flow(process_analysis),
            'casos_uso': self._create_use_cases(process_analysis),
            'manual_usuario': self._create_user_manual(process_analysis),
            'instructivo': self._create_instruction_manual(process_analysis)
        }
        
        return documentation
    
    def create_process_flow_documentation(self, process_name: str, flow_steps: List[Dict]) -> Dict:
        """
        Crea documentación de flujo de proceso (compatible con Lucidchart/Draw.io)
        
        Args:
            process_name: Nombre del proceso
            flow_steps: Pasos del flujo con decisiones y acciones
            
        Returns:
            Documentación del flujo estructurada
        """
        flow_doc = {
            'proceso': process_name,
            'tipo': 'Flujo de Proceso',
            'fecha_creacion': datetime.now().isoformat(),
            'herramienta_compatible': 'Lucidchart / Draw.io / Confluence',
            'nodos': [],
            'conexiones': [],
            'decisiones': [],
            'actores': []
        }
        
        for i, step in enumerate(flow_steps):
            node = {
                'id': f"nodo_{i+1:03d}",
                'tipo': step.get('tipo', 'proceso'),
                'descripcion': step.get('descripcion', ''),
                'actor': step.get('actor', 'Sistema'),
                'sistema': step.get('sistema', ''),
                'condicion': step.get('condicion', None),
                'orden': i + 1
            }
            flow_doc['nodos'].append(node)
            
            if step.get('tipo') == 'decision':
                flow_doc['decisiones'].append({
                    'id': f"nodo_{i+1:03d}",
                    'pregunta': step.get('descripcion', ''),
                    'opciones': step.get('opciones', ['Sí', 'No'])
                })
            
            if step.get('actor') and step.get('actor') not in flow_doc['actores']:
                flow_doc['actores'].append(step.get('actor'))
            
            if i < len(flow_steps) - 1:
                connection = {
                    'desde': f"nodo_{i+1:03d}",
                    'hacia': f"nodo_{i+2:03d}",
                    'condicion': step.get('condicion_salida', None),
                    'etiqueta': step.get('etiqueta_conexion', '')
                }
                flow_doc['conexiones'].append(connection)
        
        return flow_doc
    
    def generate_user_manual(self, system_name: str, functionalities: List[Dict]) -> Dict:
        """
        Genera manual de usuario con instructivos
        
        Args:
            system_name: Nombre del sistema
            functionalities: Lista de funcionalidades a documentar
            
        Returns:
            Manual de usuario estructurado
        """
        manual = {
            'sistema': system_name,
            'version_manual': '1.0',
            'fecha_creacion': datetime.now().isoformat(),
            'indice': [],
            'funcionalidades': []
        }
        
        for func in functionalities:
            func_doc = {
                'nombre': func.get('nombre', ''),
                'objetivo': func.get('objetivo', ''),
                'pasos': func.get('pasos', []),
                'pantallas': func.get('pantallas', []),
                'validaciones': func.get('validaciones', []),
                'errores_comunes': func.get('errores_comunes', []),
                'preguntas_frecuentes': func.get('preguntas_frecuentes', [])
            }
            manual['funcionalidades'].append(func_doc)
            manual['indice'].append(func.get('nombre', ''))
        
        return manual
    
    def _create_process_flow(self, analysis: Dict) -> Dict:
        """Crea flujo de proceso estructurado"""
        if not analysis.get('pasos'):
            return {}
        
        return {
            'inicio': analysis['pasos'][0] if analysis['pasos'] else {},
            'pasos_intermedios': analysis['pasos'][1:-1] if len(analysis['pasos']) > 2 else [],
            'fin': analysis['pasos'][-1] if len(analysis['pasos']) > 1 else {},
            'total_pasos': len(analysis['pasos'])
        }
    
    def _create_use_cases(self, analysis: Dict) -> List[Dict]:
        """Crea casos de uso del proceso"""
        use_cases = []
        for i, step in enumerate(analysis.get('pasos', [])):
            use_case = {
                'id': f"CU-{i+1:03d}",
                'nombre': step.get('descripcion', ''),
                'actor': step.get('actor', 'Usuario'),
                'precondiciones': step.get('precondiciones', []),
                'flujo_principal': [step.get('descripcion', '')],
                'flujos_alternativos': step.get('flujos_alternativos', []),
                'postcondiciones': step.get('postcondiciones', []),
                'sistema': step.get('sistema', '')
            }
            use_cases.append(use_case)
        return use_cases
    
    def _create_user_manual(self, analysis: Dict) -> Dict:
        """Crea manual de usuario básico"""
        return {
            'introduccion': f"Manual de usuario para el proceso: {analysis['proceso']}",
            'objetivo': 'Guía para usuarios finales del sistema',
            'instrucciones': [
                {
                    'paso': i+1,
                    'descripcion': step.get('descripcion', ''),
                    'accion': step.get('accion', ''),
                    'pantalla': step.get('pantalla', ''),
                    'actor': step.get('actor', 'Usuario')
                }
                for i, step in enumerate(analysis.get('pasos', []))
            ]
        }
    
    def _create_instruction_manual(self, analysis: Dict) -> Dict:
        """Crea instructivo paso a paso"""
        return {
            'titulo': f"Instructivo - {analysis['proceso']}",
            'proposito': 'Guía paso a paso para ejecutar el proceso',
            'tiempo_estimado': '15 minutos',
            'requisitos_previos': ['Acceso al sistema', 'Permisos necesarios'],
            'pasos': [
                {
                    'numero': i+1,
                    'descripcion': step.get('descripcion', ''),
                    'accion_detallada': step.get('accion_detallada', step.get('descripcion', '')),
                    'resultado_esperado': step.get('resultado_esperado', 'Paso completado'),
                    'notas': step.get('notas', [])
                }
                for i, step in enumerate(analysis.get('pasos', []))
            ]
        }


def main():
    """Ejemplo de generación de documentación"""
    from process_analyzer import ProcessAnalyzer
    
    # Analizar proceso
    analyzer = ProcessAnalyzer()
    process_steps = [
        {
            'descripcion': 'Usuario inicia sesión en el sistema',
            'actor': 'Usuario Final',
            'sistema': 'Sistema de Gestión',
            'modulo': 'Autenticación',
            'accion': 'Login',
            'pantalla': 'Pantalla de Login',
            'accion_detallada': 'Ingresar usuario y contraseña, hacer clic en "Iniciar Sesión"',
            'resultado_esperado': 'Usuario autenticado, acceso al dashboard principal'
        },
        {
            'descripcion': 'Usuario navega al módulo de solicitudes',
            'actor': 'Usuario Final',
            'sistema': 'Sistema de Gestión',
            'modulo': 'Solicitudes',
            'accion': 'Navegar',
            'pantalla': 'Dashboard',
            'accion_detallada': 'Hacer clic en menú "Solicitudes"',
            'resultado_esperado': 'Pantalla de solicitudes visible'
        },
        {
            'descripcion': 'Usuario crea nueva solicitud',
            'actor': 'Usuario Final',
            'sistema': 'Sistema de Gestión',
            'modulo': 'Solicitudes',
            'accion': 'Crear',
            'pantalla': 'Formulario de Solicitud',
            'accion_detallada': 'Completar campos obligatorios, adjuntar documentos si aplica, hacer clic en "Enviar"',
            'resultado_esperado': 'Solicitud creada y enviada para aprobación',
            'validaciones': ['Campos obligatorios completos', 'Formato de documentos válido']
        }
    ]
    
    analysis = analyzer.analyze_process('Creación de Solicitud', process_steps)
    
    # Generar documentación
    doc_generator = DocumentationGenerator()
    documentation = doc_generator.create_functional_documentation(analysis)
    
    # Guardar documentación
    with open('functional_documentation.json', 'w', encoding='utf-8') as f:
        json.dump(documentation, f, indent=2, ensure_ascii=False)
    
    print("\n" + "="*60)
    print("DOCUMENTACIÓN FUNCIONAL GENERADA")
    print("="*60)
    print(f"Proceso: {documentation['proceso']['proceso']}")
    print(f"Versión: {documentation['version']}")
    print(f"Casos de uso: {len(documentation['casos_uso'])}")
    print(f"Pasos en manual: {len(documentation['manual_usuario']['instrucciones'])}")
    print(f"\nArchivo generado: functional_documentation.json")
    print("="*60)


if __name__ == '__main__':
    main()
