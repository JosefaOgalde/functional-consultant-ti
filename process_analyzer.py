"""
Analizador de Procesos de Negocio
Levantamiento de requerimientos y análisis funcional
"""

import json
import logging
from datetime import datetime
from typing import Dict, List

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class ProcessAnalyzer:
    """Analiza procesos de negocio y levanta requerimientos"""
    
    def analyze_process(self, process_name: str, steps: List[Dict]) -> Dict:
        """
        Analiza un proceso de negocio completo
        
        Args:
            process_name: Nombre del proceso
            steps: Lista de pasos del proceso
            
        Returns:
            Análisis completo del proceso
        """
        logger.info(f"Analizando proceso: {process_name}")
        
        analysis = {
            'proceso': process_name,
            'fecha_analisis': datetime.now().isoformat(),
            'total_pasos': len(steps),
            'pasos': steps,
            'stakeholders': self._extract_stakeholders(steps),
            'sistemas_involucrados': self._extract_systems(steps),
            'puntos_criticos': self._identify_critical_points(steps),
            'requerimientos_funcionales': self._extract_functional_requirements(steps),
            'requerimientos_no_funcionales': self._get_non_functional_requirements()
        }
        
        return analysis
    
    def _extract_stakeholders(self, steps: List[Dict]) -> List[str]:
        """Extrae stakeholders del proceso"""
        stakeholders = set()
        for step in steps:
            if 'actor' in step:
                stakeholders.add(step['actor'])
        return sorted(list(stakeholders))
    
    def _extract_systems(self, steps: List[Dict]) -> List[str]:
        """Extrae sistemas involucrados"""
        systems = set()
        for step in steps:
            if 'sistema' in step:
                systems.add(step['sistema'])
        return sorted(list(systems))
    
    def _identify_critical_points(self, steps: List[Dict]) -> List[str]:
        """Identifica puntos críticos del proceso"""
        critical = []
        for step in steps:
            if step.get('critico', False):
                critical.append(step.get('descripcion', ''))
        return critical
    
    def _extract_functional_requirements(self, steps: List[Dict]) -> List[Dict]:
        """Extrae requerimientos funcionales"""
        requirements = []
        for i, step in enumerate(steps):
            req = {
                'id': f"RF-{i+1:03d}",
                'descripcion': step.get('descripcion', ''),
                'prioridad': step.get('prioridad', 'Media'),
                'sistema': step.get('sistema', ''),
                'actor': step.get('actor', ''),
                'modulo': step.get('modulo', 'General')
            }
            requirements.append(req)
        return requirements
    
    def _get_non_functional_requirements(self) -> List[Dict]:
        """Retorna requerimientos no funcionales estándar"""
        return [
            {
                'id': 'RNF-001',
                'tipo': 'Performance',
                'descripcion': 'El sistema debe responder en menos de 3 segundos para operaciones estándar'
            },
            {
                'id': 'RNF-002',
                'tipo': 'Seguridad',
                'descripcion': 'Acceso controlado por roles y permisos, autenticación requerida'
            },
            {
                'id': 'RNF-003',
                'tipo': 'Usabilidad',
                'descripcion': 'Interfaz intuitiva y fácil de usar, compatible con navegadores estándar'
            },
            {
                'id': 'RNF-004',
                'tipo': 'Disponibilidad',
                'descripcion': 'Sistema disponible 99% del tiempo, con respaldo y recuperación de datos'
            }
        ]


def main():
    """Ejemplo de análisis de proceso"""
    analyzer = ProcessAnalyzer()
    
    # Ejemplo: Proceso de aprobación de solicitudes
    process_steps = [
        {
            'descripcion': 'Usuario crea solicitud en sistema',
            'actor': 'Usuario Final',
            'sistema': 'Sistema de Gestión',
            'modulo': 'Solicitudes',
            'prioridad': 'Alta',
            'critico': True
        },
        {
            'descripcion': 'Sistema valida datos de la solicitud',
            'actor': 'Sistema',
            'sistema': 'Sistema de Gestión',
            'modulo': 'Validaciones',
            'prioridad': 'Alta'
        },
        {
            'descripcion': 'Solicitud enviada a aprobador',
            'actor': 'Sistema',
            'sistema': 'Sistema de Gestión',
            'modulo': 'Workflow',
            'prioridad': 'Media'
        },
        {
            'descripcion': 'Aprobador revisa y aprueba/rechaza',
            'actor': 'Aprobador',
            'sistema': 'Sistema de Gestión',
            'modulo': 'Aprobaciones',
            'prioridad': 'Alta',
            'critico': True
        },
        {
            'descripcion': 'Notificación enviada al usuario',
            'actor': 'Sistema',
            'sistema': 'Sistema de Notificaciones',
            'modulo': 'Comunicaciones',
            'prioridad': 'Baja'
        }
    ]
    
    analysis = analyzer.analyze_process('Aprobación de Solicitudes', process_steps)
    
    # Guardar análisis
    with open('process_analysis.json', 'w', encoding='utf-8') as f:
        json.dump(analysis, f, indent=2, ensure_ascii=False)
    
    print("\n" + "="*60)
    print("ANÁLISIS DE PROCESO COMPLETADO")
    print("="*60)
    print(f"Proceso: {analysis['proceso']}")
    print(f"Total de pasos: {analysis['total_pasos']}")
    print(f"Stakeholders: {', '.join(analysis['stakeholders'])}")
    print(f"Sistemas: {', '.join(analysis['sistemas_involucrados'])}")
    print(f"Requerimientos funcionales: {len(analysis['requerimientos_funcionales'])}")
    print(f"Requerimientos no funcionales: {len(analysis['requerimientos_no_funcionales'])}")
    print(f"\nArchivo generado: process_analysis.json")
    print("="*60)


if __name__ == '__main__':
    main()
