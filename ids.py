#!/usr/bin/env python3
"""
IDS Simple - Sistema de Detección de Intrusiones
Autor: zarateaz
"""

print("""
╔═══════════════════════════════════════════════════════════╗
║     IDS-SIMPLE - Sistema de Detección de Intrusiones     ║
║                    Versión 1.0                            ║
╚═══════════════════════════════════════════════════════════╝
""")

import time
import random
from datetime import datetime

class IDSSimple:
    def __init__(self):
        self.paquetes_analizados = 0
        self.anomalias_detectadas = 0
        self.alertas = []
    
    def simular_captura_paquete(self):
        """Simula la captura de un paquete de red"""
        paquete = {
            'ip_origen': f"192.168.1.{random.randint(1, 254)}",
            'ip_destino': f"192.168.1.{random.randint(1, 254)}",
            'puerto': random.choice([80, 443, 22, 21, 3389, 8080]),
            'tamaño': random.randint(64, 1500),
            'timestamp': datetime.now().strftime("%H:%M:%S")
        }
        return paquete
    
    def es_anomalo(self, paquete):
        """Detecta si un paquete es sospechoso"""
        # Puertos peligrosos
        puertos_peligrosos = [22, 21, 3389, 23]
        
        # Tamaño sospechoso
        if paquete['tamaño'] > 1400:
            return True, "Tamaño de paquete sospechoso"
        
        # Puerto peligroso
        if paquete['puerto'] in puertos_peligrosos:
            return True, "Puerto de alto riesgo"
        
        # Simulación aleatoria de anomalía
        if random.random() < 0.1:  # 10% de probabilidad
            return True, "Patrón de tráfico anómalo"
        
        return False, "Normal"
    
    def generar_alerta(self, paquete, razon):
        """Genera una alerta de seguridad"""
        alerta = f"""
        🚨 ALERTA DE SEGURIDAD 🚨
        Hora: {paquete['timestamp']}
        IP Origen: {paquete['ip_origen']}
        IP Destino: {paquete['ip_destino']}
        Puerto: {paquete['puerto']}
        Razón: {razon}
        {'─' * 50}
        """
        self.alertas.append(alerta)
        print(alerta)
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas del análisis"""
        print(f"""
        📊 ESTADÍSTICAS
        {'═' * 50}
        Paquetes analizados: {self.paquetes_analizados}
        Anomalías detectadas: {self.anomalias_detectadas}
        Tasa de anomalías: {(self.anomalias_detectadas/self.paquetes_analizados*100) if self.paquetes_analizados > 0 else 0:.2f}%
        Total de alertas: {len(self.alertas)}
        {'═' * 50}
        """)
    
    def iniciar(self, duracion=30):
        """Inicia el monitoreo de red"""
        print(f"[+] Iniciando monitoreo por {duracion} segundos...")
        print("[+] Presiona Ctrl+C para detener\n")
        
        tiempo_inicio = time.time()
        
        try:
            while time.time() - tiempo_inicio < duracion:
                # Simular captura de paquete
                paquete = self.simular_captura_paquete()
                self.paquetes_analizados += 1
                
                # Analizar paquete
                es_anomalo, razon = self.es_anomalo(paquete)
                
                # Mostrar progreso
                print(f"[{paquete['timestamp']}] Analizando: {paquete['ip_origen']}:{paquete['puerto']} → {paquete['ip_destino']} ", end="")
                
                if es_anomalo:
                    print("❌ ANOMALÍA")
                    self.anomalias_detectadas += 1
                    self.generar_alerta(paquete, razon)
                else:
                    print("✅ OK")
                
                time.sleep(0.5)
        
        except KeyboardInterrupt:
            print("\n\n[!] Detenido por el usuario")
        
        # Mostrar estadísticas finales
        self.mostrar_estadisticas()

# Ejecutar el IDS
if __name__ == "__main__":
    ids = IDSSimple()
    ids.iniciar(duracion=30)  # Monitorear por 30 segundos
