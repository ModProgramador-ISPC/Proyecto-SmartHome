# SmartHome – Hacknet

## Ejecución de archivo SQL en un DBMS online

Para probar los scripts de **SmartHome**, se pueden realizar de dos maneras:

1. **Acceso directo al link de ejecución**  
   👉 [OneCompiler - Script cargado](https://onecompiler.com/mysql/43z8pec9m)

2. **Ejecución manual en OneCompiler**
   1. Ingresar a [OneCompiler](https://onecompiler.com/).
   2. Seleccionar el motor de base de datos **MySQL**.
   3. Preparar el área de trabajo:
      - OneCompiler carga un esquema por defecto.  
      - Borrar todo el contenido que aparece en el panel `queries.sql`.  
   4. Pegar el archivo SQL:
      - Abrir el archivo **Hacknet-SmartHome - ev6.sql**, y copiar desde la línea 5 hasta la 281, y pegarla en onecompiler en pestaña queries.sql.
	  Estas lineas (5 al 281)  contienen la creación de tablas, los INSERT, consultas simples que muestran cada tabla, consultas multitablas y subconsultas.

   5. Haz clic en **Run** para ejecutar:
      - Esto permite comprobar que todas las tablas se crearon correctamente.  
      - Se Veran los datos cargados en cada tabla, y las distintas consultas.
