# Handling of Unit Tests with Django and Pytest

- **Archivo de configuración `sonar-project.properties`: Este archivo es el que genera la conexión con la ejecución local de SonarQube**

sonar.projectKey=project_back   ← *Este DEBE coincidir con el projectKey del proyecto en Sonar.*
sonar.projectName=Project Back  ← *Lo recomendable es que coimncida tambien con el nombre del proyecto*
sonar.sources=.
sonar.language=py
sonar.python.coverage.reportPaths=coverage.xml ← *Este hace referencia al archivo de analisis/reporte del codigo con las pruebas unitarias realizadas por Pytest*
sonar.sourceEncoding=UTF-8
sonar.host.url=http://localhost:9000 ← *Esto hostea el puerto donde se esta ejecutando sonar para finaliza la conexion*

- **Comandos para generar reporte de coverage: En la terminal se deben ejecutar estos comando para generar el archivo .coverage y coverage.xml**

`coverage run manage.py test`
`coverage xml -o coverage.xml` 
`coverage xml` ← *Este comando se ejecuta cuando ya se tiene creado el archivo coverage.xml y se van a agregar mas pruebas*

- **Este comando se ejecuta despues de haber creado/actualizado el archivo coverage.xml, el token que se usa para realizar el analisis del codigo, es el que arroja la creacion del proyecto en Sonar. Si se llega a perder este TK simplemnete se crea uno nuevo en la pestaña security y en la conexion que se hace en el archivo sonar-project.properties se deja el projectKey del proyecto donde se va a guardar el analisis**

sonar-scanner -D sonar.login=sqa_324bd9ccf2c553d98ec371c9bb8805143c59148f
