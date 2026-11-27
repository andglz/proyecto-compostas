# Proyecto informativo: Compostas

Sitio web escolar desarrollado con Django, HTML, CSS y Bootstrap. Su propósito es explicar qué es una composta, qué materiales se pueden utilizar, cómo elaborarla y cuáles son sus beneficios.

## Requisitos
- Python 3.10 o superior
- Git (para trabajar con GitHub)
- Visual Studio Code

## Instalación en Windows (PowerShell)

1. Abre esta carpeta en Visual Studio Code.
2. Abre Terminal > New Terminal.
3. Crea y activa un entorno virtual:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la activación, ejecuta:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

4. Instala Django:
```powershell
python -m pip install -r requirements.txt
```

5. Crea la base de datos:
```powershell
python manage.py migrate
```

6. Inicia el servidor:
```powershell
python manage.py runserver
```

7. Abre http://127.0.0.1:8000/

## Panel de administración
Crea un usuario administrador:
```powershell
python manage.py createsuperuser
```
Después entra a http://127.0.0.1:8000/admin/

## Git y GitHub
Crea un repositorio vacío en GitHub llamado `proyecto-compostas-django`. En la terminal, dentro de esta carpeta:

```powershell
git init
git add .
git commit -m "Primer avance: sitio informativo de compostas"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/proyecto-compostas-django.git
git push -u origin main
```

Reemplaza `TU-USUARIO` por tu usuario real de GitHub.

## Estructura
- `config/`: configuración general del proyecto Django.
- `compostas/`: aplicación principal, modelos, vistas y administración.
- `templates/`: páginas HTML.
- `static/css/`: estilos propios.

## Investigación: ¿Qué es una composta?
La composta es un abono orgánico que se obtiene mediante la descomposición controlada de residuos orgánicos, como restos de frutas y verduras, hojas secas y pequeñas ramas. Durante este proceso, microorganismos transforman los materiales en una sustancia oscura y rica en materia orgánica que puede mejorar el suelo.

### Materiales que se pueden utilizar
- Materiales húmedos o verdes: cáscaras y restos de frutas y verduras, posos de café y restos de plantas.
- Materiales secos o cafés: hojas secas, cartón sin plastificar, papel sin tintas brillantes y pequeñas ramas.

### Materiales que conviene evitar
- Carne, pescado, huesos y productos lácteos.
- Aceites y comida muy grasosa.
- Excrementos de perros y gatos.
- Plantas enfermas o materiales tratados con químicos.

### Pasos para elaborar una composta
1. Elegir un recipiente o un espacio ventilado en el suelo.
2. Colocar una capa de material seco.
3. Agregar una capa de residuos orgánicos húmedos.
4. Alternar capas y mantener la mezcla ligeramente húmeda, sin empaparla.
5. Remover periódicamente para permitir la entrada de aire.
6. Esperar a que los materiales se descompongan y se conviertan en un material oscuro, suelto y con olor a tierra.

El tiempo puede variar según los materiales, la humedad, la temperatura y el mantenimiento.

### Beneficios
- Ayuda a aprovechar residuos orgánicos.
- Puede reducir la cantidad de basura que llega a los rellenos sanitarios.
- Aporta materia orgánica al suelo.
- Puede mejorar la estructura y la retención de humedad del suelo.
- Favorece prácticas de cuidado ambiental.

### Fuentes para ampliar la investigación
- Agencia de Protección Ambiental de Estados Unidos (EPA), información sobre compostaje: https://www.epa.gov/recycle/composting-home
- Secretaría de Medio Ambiente y Recursos Naturales (SEMARNAT): https://www.gob.mx/semarnat
- Organización de las Naciones Unidas para la Alimentación y la Agricultura (FAO): https://www.fao.org/

## Planeación por Sprints (propuesta de organización)
Los Sprints se organizan como periodos cortos de trabajo. Esta es una propuesta para dividir el desarrollo del sitio; ajusta fechas y responsables a lo que indique el docente.

### Sprint 1: Planeación e investigación
**Objetivo:** definir el propósito y contenido del sitio.
- Investigar qué es una composta.
- Identificar materiales permitidos y materiales que se deben evitar.
- Redactar pasos y beneficios.
- Crear repositorio en GitHub.
**Entregable:** investigación y repositorio inicial.

### Sprint 2: Configuración del proyecto
**Objetivo:** preparar la estructura técnica.
- Crear proyecto Django.
- Crear aplicación `compostas`.
- Configurar plantillas y archivos estáticos.
- Crear la primera página de inicio.
**Entregable:** proyecto funcionando localmente.

### Sprint 3: Desarrollo del contenido
**Objetivo:** mostrar la información de manera clara.
- Crear secciones de qué es, materiales, pasos y beneficios.
- Diseñar navegación adaptable con Bootstrap.
- Agregar estilos propios.
**Entregable:** página informativa completa.

### Sprint 4: Administración y pruebas
**Objetivo:** permitir administrar y verificar contenido.
- Registrar el modelo de consejos en Django Admin.
- Revisar navegación y presentación en distintos tamaños.
- Corregir errores y comprobar que las páginas cargan.
**Entregable:** sitio probado y panel administrativo disponible.

### Sprint 5: Documentación y despliegue
**Objetivo:** documentar y preparar la publicación.
- Completar README.
- Guardar cambios en GitHub.
- Investigar opciones de despliegue.
- Probar la publicación si el docente lo solicita.
**Entregable:** documentación y proyecto listo para desplegar.

## Investigación: opciones de despliegue
- **ngrok:** crea un túnel temporal desde internet hacia un servidor que se ejecuta en una computadora local. Es útil para demostraciones y pruebas, pero no equivale a un alojamiento permanente.
- **PythonAnywhere:** plataforma que permite alojar aplicaciones Python y Django. Tiene planes y límites que pueden cambiar; revisar su página oficial antes de elegir un plan.
- **Railway:** plataforma de despliegue de aplicaciones. El costo depende del uso y del plan vigente; revisar sus precios oficiales. En el pizarrón se anotó `$5`, pero se debe confirmar el precio actual antes de contratar.

Enlaces oficiales:
- ngrok: https://ngrok.com/
- PythonAnywhere: https://www.pythonanywhere.com/
- Railway: https://railway.com/pricing

**Nota:** no se configuró ningún pago real ni se contrató alojamiento. La aplicación se ejecuta localmente hasta que se realice el despliegue.
