# 🛡️ IDS-Simple - Sistema de Detección de Intrusiones

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

Sistema simple de Detección de Intrusiones que simula la captura y análisis de tráfico de red.

## 🚀 Características

- ✅ Simulación de captura de paquetes de red
- ✅ Detección de anomalías en tiempo real
- ✅ Sistema de alertas automático
- ✅ Estadísticas detalladas
- ✅ Sin dependencias externas (solo Python)

## 💻 Instalación
```bash
git clone https://github.com/zarateaz/ids-simple.git
cd ids-simple
```

## 🎮 Uso
```bash
python3 ids.py
```

## 📊 Ejemplo de Salida
```
╔═══════════════════════════════════════════════════════════╗
║     IDS-SIMPLE - Sistema de Detección de Intrusiones     ║
║                    Versión 1.0                            ║
╚═══════════════════════════════════════════════════════════╝

[+] Iniciando monitoreo por 30 segundos...

[14:32:15] Analizando: 192.168.1.45:80 → 192.168.1.1 ✅ OK
[14:32:16] Analizando: 192.168.1.100:22 → 192.168.1.5 ❌ ANOMALÍA

        🚨 ALERTA DE SEGURIDAD 🚨
        Hora: 14:32:16
        IP Origen: 192.168.1.100
        Puerto: 22
        Razón: Puerto de alto riesgo
```

## ⚠️ Disclaimer

Esta herramienta es solo para fines educativos.

## 📝 Licencia

MIT License

## 👤 Autor

**zarateaz** - [GitHub](https://github.com/zarateaz)

---
⭐ Dale una estrella si te fue útil!
