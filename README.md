# MAS GUI — Interfaz Gráfica Estilo Windows 11

## Descripción

Crear una interfaz gráfica **estilo Windows 11 Fluent Design** en **Python** usando `PyQt6` + `PyQt-Fluent-Widgets` que sirva como frontend visual para los scripts `.cmd` existentes de MAS v3.11. La GUI **no modifica** ningún script — simplemente los invoca con los parámetros correctos y muestra la salida en tiempo real.

## Mockup de Referencia

![Mockup de la GUI estilo Windows 11](mas_gui_mockup_1778121849662.png)

## Decisión de Tecnología: Python + PyQt6 + PyQt-Fluent-Widgets

> [!TIP]
> `PyQt-Fluent-Widgets` es una librería que **replica exactamente** el diseño Fluent Design de Windows 11 — incluyendo efecto Mica/Acrylic, NavigationBar, Cards, ToggleSwitches, y todas las animaciones nativas.

| Aspecto | Detalle |
|---|---|
| **Lenguaje** | Python 3.10+ |
| **UI Framework** | `PyQt6` + `PyQt-Fluent-Widgets` |
| **Look & Feel** | Windows 11 Fluent Design (Mica, Acrylic, Cards) |
| **Dark Mode** | Nativo, idéntico a Windows 11 |
| **Ejecución de scripts** | `QProcess` con lectura asíncrona de stdout |
| **Empaquetado** | `PyInstaller` para generar un `.exe` standalone |
| **Requisito de admin** | Se solicita elevación UAC al inicio |

> [!IMPORTANT]
> La GUI solo funciona en **Windows** porque los scripts `.cmd` son exclusivos de Windows. El desarrollo se puede hacer desde Linux, pero las pruebas finales deben hacerse en una VM Windows.

## Open Questions

> [!IMPORTANT]
> **¿Quieres que genere un ícono personalizado** para el `.exe` final con el logo de MAS?

> [!IMPORTANT]
> **¿Prefieres Dark mode o Light mode por defecto?** (El usuario podrá cambiarlo). Mi recomendación: Dark mode.

## Proposed Changes

### Estructura del proyecto

```
MAS/
├── All-In-One-Version-KL/           # Existente (SIN CAMBIOS)
├── Separate-Files-Version/           # Existente (SIN CAMBIOS)
│   ├── Activators/
│   │   ├── HWID_Activation.cmd
│   │   ├── Ohook_Activation_AIO.cmd
│   │   ├── TSforge_Activation.cmd
│   │   └── Online_KMS_Activation.cmd
│   ├── Check_Activation_Status.cmd
│   ├── Change_Windows_Edition.cmd
│   ├── Change_Office_Edition.cmd
│   ├── Extract_OEM_Folder.cmd
│   └── Troubleshoot.cmd
└── GUI/                              # [NEW] — Todo nuevo
    ├── main.py                       # Entry point
    ├── app.py                        # Clase principal MASWindow
    ├── pages/
    │   ├── __init__.py
    │   ├── home_page.py              # Dashboard con info del sistema
    │   ├── hwid_page.py              # Activación HWID
    │   ├── ohook_page.py             # Activación Ohook
    │   ├── tsforge_page.py           # Activación TSforge
    │   ├── kms_page.py               # Activación Online KMS
    │   ├── status_page.py            # Check Activation Status
    │   ├── edition_page.py           # Cambiar edición Win/Office
    │   ├── troubleshoot_page.py      # Herramientas de diagnóstico
    │   └── about_page.py             # Info y créditos
    ├── components/
    │   ├── __init__.py
    │   ├── terminal_widget.py        # Terminal output integrado
    │   └── script_runner.py          # Motor de ejecución de scripts
    ├── utils/
    │   ├── __init__.py
    │   ├── paths.py                  # Resolución de rutas a los .cmd
    │   ├── system_info.py            # Detección de info del sistema
    │   └── admin.py                  # Elevación UAC
    ├── assets/
    │   └── icon.ico
    ├── requirements.txt
    └── build.bat                     # Compilar con PyInstaller
```

---

### Componente: Core de la Aplicación

#### [NEW] main.py
Entry point que:
- Verifica permisos de administrador (UAC)
- Inicializa `QApplication` con tema Fluent
- Lanza `MASWindow`

#### [NEW] app.py — `MASWindow(FluentWindow)`
Ventana principal heredando de `FluentWindow` (provee Mica background automático):
- **Dimensiones**: `1000x650`, centrada
- **NavigationBar** izquierda tipo Windows 11 Settings con:
  - Íconos Fluent reales (`FluentIcon`)
  - Separadores entre secciones
  - Tooltip en cada item
- **Stacked Widget** para cambiar entre páginas
- Barra de título personalizada con efecto Mica

---

### Componente: Páginas

#### [NEW] home_page.py — Dashboard
Cards con información del sistema:
- **Card 1**: Info de Windows (Edición, Build, Estado de activación)
- **Card 2**: Info de Office (Versión, Estado)
- **Card 3**: Accesos rápidos a las acciones más comunes
- Se obtiene info via `subprocess` ejecutando comandos WMI/PowerShell

#### [NEW] hwid_page.py — HWID Activation
- `HeaderCardWidget` con título "HWID Activation"
- `BodyLabel` con descripción del método
- `InfoBar` indicando: "Windows 10/11 • Permanente"
- `SwitchButton` toggle: "No cambiar edición"
- `PrimaryPushButton` grande: "⚡ Activar Windows"
- Al hacer clic → ejecuta `HWID_Activation.cmd /HWID` (o con `/HWID-NoEditionChange`)

#### [NEW] ohook_page.py — Ohook Activation
- Card con descripción
- `InfoBar`: "Office 2013-2024 • Permanente"
- `PrimaryPushButton`: "📎 Activar Office" → `Ohook_Activation_AIO.cmd /Ohook`
- `PushButton` secundario: "Desinstalar Ohook" → `/Ohook-Uninstall`

#### [NEW] tsforge_page.py — TSforge Activation
Layout con **sub-cards** para cada opción:
- Card "Windows" → `/Z-Windows`
- Card "ESU" → `/Z-ESU`
- Card "Office (Todo)" → `/Z-Office`
- Card "Project/Visio" → `/Z-ProjectVisio`
- Card "Activar Todo" → `/Z-WindowsESUOffice` (destacada)
- `ExpandSettingCard` colapsable "Opciones Avanzadas":
  - KMS Host Windows → `/Z-WinHost`
  - KMS Host Office → `/Z-OffHost`
  - APPX Sideloading → `/Z-APPX`
  - Resetear → `/Z-Reset`
- `ComboBox` para seleccionar método: Auto/StaticCID/ZeroCID/KMS4k

#### [NEW] kms_page.py — Online KMS
- Cards para Windows, Office, Project/Visio, Todo
- `SwitchButton`: "Tarea de renovación automática" (on/off)
- `SwitchButton`: "Cambiar edición si es necesario"
- `LineEdit` opcional: Servidor KMS personalizado
- `LineEdit` opcional: Puerto
- `PushButton`: "Desinstalar KMS" → `/K-Uninstall`

#### [NEW] status_page.py — Check Status
- `PrimaryPushButton`: "Verificar Estado de Activación"
- Ejecuta `Check_Activation_Status.cmd` y muestra resultado en terminal

#### [NEW] edition_page.py — Cambiar Edición
- `SegmentedWidget` tabs: "Windows" | "Office"
- Tab Windows: Botón "Cambiar Edición de Windows" → `Change_Windows_Edition.cmd`
- Tab Office: Botón "Cambiar Edición de Office" → `Change_Office_Edition.cmd`
- Nota: estos scripts son interactivos, se abren en CMD separado

#### [NEW] troubleshoot_page.py — Solucionar Problemas
Cards con cada herramienta:
- "DISM RestoreHealth" → Abre `Troubleshoot.cmd` (interactivo)
- "SFC Scannow"
- "Fix WMI"
- "Fix Licensing"
- "Fix WPA Registry"

#### [NEW] about_page.py — Acerca de
- Logo + versión
- Enlaces a GitHub y massgrave.dev
- Créditos

---

### Componente: Terminal Integrado

#### [NEW] terminal_widget.py — `TerminalWidget(QWidget)`

Widget personalizado que simula una terminal dentro de la app:

```python
class TerminalWidget(QWidget):
    """Terminal integrado para mostrar output de scripts en tiempo real"""
    
    # QTextEdit con fuente monoespaciada (Cascadia Code / Consolas)
    # Fondo oscuro (#0d1117), texto gris claro (#c9d1d9)
    # Colores ANSI básicos para Success (verde), Error (rojo), Info (azul)
    # Auto-scroll al final
    # Botón "Limpiar" (🗑️) y "Detener" (⏹️)
    # Barra de progreso indeterminada mientras un script se ejecuta
```

Características:
- Parse de colores de la salida de los scripts `.cmd`
- Detección de `[Successful]` → verde, `[Failed]` → rojo
- Botón para copiar output al portapapeles
- Se muestra como panel inferior fijo (se puede minimizar/expandir)

---

### Componente: Motor de Ejecución

#### [NEW] script_runner.py — `ScriptRunner(QObject)`

Motor que ejecuta los scripts `.cmd` de forma asíncrona:

```python
class ScriptRunner(QObject):
    """Ejecuta scripts .cmd y emite señales con el output"""
    
    output_received = Signal(str)     # Línea de output
    script_finished = Signal(int)     # Exit code
    script_error = Signal(str)        # Error message
    
    def run_script(self, script_name, parameters=[]):
        """
        1. Resuelve ruta completa: ../Separate-Files-Version/[script]
        2. Construye comando: cmd.exe /c "ruta_script" param1 param2
        3. Ejecuta con QProcess (no bloquea la UI)
        4. Lee stdout/stderr línea por línea
        5. Emite output_received por cada línea
        6. Al terminar emite script_finished
        """
    
    def stop(self):
        """Mata el proceso actual"""
```

**Mapeo de scripts y parámetros:**

| Acción | Script | Parámetros |
|---|---|---|
| HWID Activate | `Activators/HWID_Activation.cmd` | `/HWID` |
| HWID (no edition change) | `Activators/HWID_Activation.cmd` | `/HWID-NoEditionChange` |
| Ohook Activate | `Activators/Ohook_Activation_AIO.cmd` | `/Ohook` |
| Ohook Uninstall | `Activators/Ohook_Activation_AIO.cmd` | `/Ohook-Uninstall` |
| TSforge Windows | `Activators/TSforge_Activation.cmd` | `/Z-Windows` |
| TSforge ESU | `Activators/TSforge_Activation.cmd` | `/Z-ESU` |
| TSforge Office | `Activators/TSforge_Activation.cmd` | `/Z-Office` |
| TSforge Project/Visio | `Activators/TSforge_Activation.cmd` | `/Z-ProjectVisio` |
| TSforge All | `Activators/TSforge_Activation.cmd` | `/Z-WindowsESUOffice` |
| TSforge WinHost | `Activators/TSforge_Activation.cmd` | `/Z-WinHost` |
| TSforge OffHost | `Activators/TSforge_Activation.cmd` | `/Z-OffHost` |
| TSforge APPX | `Activators/TSforge_Activation.cmd` | `/Z-APPX` |
| TSforge Reset | `Activators/TSforge_Activation.cmd` | `/Z-Reset` |
| TSforge Method | `Activators/TSforge_Activation.cmd` | `/Z-SCID` or `/Z-ZCID` or `/Z-KMS4k` |
| KMS Windows | `Activators/Online_KMS_Activation.cmd` | `/K-Windows` |
| KMS Office | `Activators/Online_KMS_Activation.cmd` | `/K-Office` |
| KMS Project/Visio | `Activators/Online_KMS_Activation.cmd` | `/K-ProjectVisio` |
| KMS All | `Activators/Online_KMS_Activation.cmd` | `/K-WindowsOffice` |
| KMS No Renewal | `Activators/Online_KMS_Activation.cmd` | `/K-NoRenewalTask` |
| KMS No Edition Change | `Activators/Online_KMS_Activation.cmd` | `/K-NoEditionChange` |
| KMS Uninstall | `Activators/Online_KMS_Activation.cmd` | `/K-Uninstall` |
| KMS Custom Server | `Activators/Online_KMS_Activation.cmd` | `/K-Server-NAME` |
| KMS Custom Port | `Activators/Online_KMS_Activation.cmd` | `/K-Port-PORT` |
| Check Status | `Check_Activation_Status.cmd` | — |
| Change Win Edition | `Change_Windows_Edition.cmd` | — (interactivo) |
| Change Office Edition | `Change_Office_Edition.cmd` | — (interactivo) |
| Troubleshoot | `Troubleshoot.cmd` | — (interactivo) |
| Extract OEM | `Extract_OEM_Folder.cmd` | — |

> [!WARNING]
> Los scripts interactivos (Change Edition, Troubleshoot) requieren input del usuario. Se abrirán en una ventana CMD separada (`cmd.exe /c start`), ya que no se pueden automatizar completamente desde la GUI.

---

### Componente: Utilidades

#### [NEW] paths.py
Resuelve rutas relativas a los scripts `.cmd` desde la ubicación de la GUI.

#### [NEW] system_info.py
Obtiene info del sistema para el dashboard:
- Edición y build de Windows via `reg query`
- Estado de activación via `slmgr /dli`
- Versión de Office instalada via registry
- Todo ejecutado con `subprocess` de forma asíncrona

#### [NEW] admin.py
Verifica y solicita elevación UAC usando `ctypes.windll.shell32.ShellExecuteW`.

---

### Componente: Empaquetado

#### [NEW] requirements.txt
```
PyQt6>=6.5.0
PyQt6-Fluent-Widgets>=1.5.0
```

#### [NEW] build.bat
```batch
pip install pyinstaller
pyinstaller --onefile --windowed --icon=assets/icon.ico --name="MAS_GUI" main.py
```

---

## Diseño Visual — Windows 11 Fluent Design

### Tema Oscuro (por defecto)

| Elemento | Valor |
|---|---|
| **Background** | Mica Dark (automático de FluentWindow) |
| **Navigation** | `NavigationInterface` tipo Win11 Settings |
| **Cards** | `SimpleCardWidget` con `border-radius: 8px` |
| **Botones principales** | `PrimaryPushButton` — azul acento `#0078d4` |
| **Toggle switches** | `SwitchButton` — nativo Fluent |
| **Info bars** | `InfoBar` — éxito/error/warning nativos |
| **Terminal** | `QTextEdit` custom — fondo `#0d1117`, Cascadia Code |
| **Iconos** | `FluentIcon` — set completo de íconos de Windows 11 |

### Componentes Fluent utilizados

- `FluentWindow` — Ventana con Mica
- `NavigationInterface` — Sidebar
- `SimpleCardWidget` — Cards
- `PrimaryPushButton` / `PushButton` — Botones
- `SwitchButton` — Toggles
- `ComboBox` — Dropdowns
- `LineEdit` — Inputs
- `InfoBar` — Notificaciones
- `SegmentedWidget` — Tabs
- `ExpandSettingCard` — Secciones colapsables
- `ProgressBar` — Progreso
- `SubtitleLabel` / `BodyLabel` — Tipografía

---

## Verification Plan

### Automated Tests
- Verificar que todos los scripts `.cmd` existen en las rutas esperadas
- Verificar que los parámetros de cada script se construyen correctamente
- Verificar que `ScriptRunner` emite signals correctamente

### Manual Verification
1. Ejecutar la GUI en una VM con Windows 10/11
2. Verificar que cada botón invoca el script correcto con los parámetros correctos
3. Verificar que la salida del terminal se muestra en tiempo real
4. Verificar que la elevación UAC funciona
5. Verificar look & feel Fluent Design (Mica, animaciones, dark mode)
6. Compilar con PyInstaller y verificar que el `.exe` funciona standalone
