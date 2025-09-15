# SmartHome – Hacknet

## Ejecución de los archivos SQL en un DBMS online

Para probar los scripts de **SmartHome**, se pueden realizar de dos maneras:

1. **Acceso directo al link de ejecución**  
   👉 [OneCompiler - Script cargado](https://onecompiler.com/mysql/43wsp2vj3)

2. **Ejecución manual en OneCompiler**
   1. Ingresar a [OneCompiler](https://onecompiler.com/).
   2. Seleccionar el motor de base de datos **MySQL**.
   3. Preparar el área de trabajo:
      - OneCompiler carga un esquema por defecto.  
      - Borrar todo el contenido que aparece en el panel `queries.sql`.  
   4. Pegar el archivo SQL:
      - Copia y pega el archivo **DDL_y_DML_juntos.sql**  
        (contiene la creación de tablas, los `INSERT` y las consultas que muestran los datos cargados).
   5. Haz clic en **Run** para ejecutar:
      - Esto permite comprobar que todas las tablas se crearon correctamente.  
      - Se Veran los datos cargados en cada tabla.
