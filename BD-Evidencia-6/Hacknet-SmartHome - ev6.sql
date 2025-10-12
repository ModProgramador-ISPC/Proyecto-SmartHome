-- Crear base de datos
create database if not exists smarthome;
use smarthome;

-- Tabla Roles
create table roles(
	id int auto_increment primary key,
    nombre varchar(25) not null unique
);

-- Tabla Usuarios
create table usuarios (
	dni int primary key,
    nombre varchar(25),
    apellido varchar(25),
    telefono varchar(13),
    contrasena varchar(25),
    rol_id int not null,
    foreign key (rol_id) references roles(id) on delete restrict
);

-- Tabla Viviendas
create table viviendas(
	id int auto_increment primary key,
    nombre varchar(25) not null
);

-- Tabla intermedia Usuario x Vivienda
create table usuarioXVivienda(
	usuario_dni int not null,
    vivienda_id int not null,
    primary key (usuario_dni, vivienda_id),
    foreign key (usuario_dni) references usuarios(dni) on delete cascade,
    foreign key (vivienda_id) references viviendas(id) on delete cascade
);

-- Tabla Habitaciones
create table habitaciones(
	id int auto_increment primary key,
    nombre varchar(25) not null,
    id_vivienda int not null,
    foreign key (id_vivienda) references viviendas(id) on delete cascade
);

-- Tabla Tipos de dispositivos
create table tipos(
	id int auto_increment primary key,
    nombre varchar(25) not null
);

-- Tabla Dispositivos
create table dispositivos(
	id int auto_increment primary key,
    nombre varchar(25) not null,
    marca varchar(25),
    modelo varchar(25),
    estado boolean not null,
    id_tipo int not null,
    id_habitacion int not null,
    foreign key (id_tipo) references tipos(id) on delete restrict,
    foreign key (id_habitacion) references habitaciones(id) on delete cascade
);

-- Tabla Automatizaciones
create table automatizaciones(
	id int auto_increment primary key,
    nombre varchar(25) not null,
    id_usuario int not null,
    foreign key (id_usuario) references usuarios(dni) on delete cascade
);

-- Tabla intermedia Automatización x Dispositivo
create table automatizacionXDispositivo(
	dispositivo_id int not null,
    automatizacion_id int not null,
    primary key(dispositivo_id, automatizacion_id),
    foreign key (dispositivo_id) references dispositivos(id) on delete cascade,
    foreign key (automatizacion_id) references automatizaciones(id) on delete cascade
);

insert into roles (nombre) values
('Admin'),
('Usuario');

insert into usuarios (dni, nombre, apellido, telefono, contrasena, rol_id) values
(1001, 'Juan', 'Perez', '111111111', 'pass1', 1),
(1002, 'Ana', 'Lopez', '222222222', 'pass2', 1),
(1003, 'Luis', 'Martinez', '333333333', 'pass3', 2),
(1004, 'Carla', 'Suarez', '444444444', 'pass4', 2),
(1005, 'Diego', 'Fernandez', '555555555', 'pass5', 2),
(1006, 'Lucia', 'Garcia', '666666666', 'pass6', 2),
(1007, 'Mario', 'Ramos', '777777777', 'pass7', 2),
(1008, 'Sofia', 'Castro', '888888888', 'pass8', 2),
(1009, 'Pedro', 'Alvarez', '999999999', 'pass9', 2),
(1010, 'Marta', 'Diaz', '101010101', 'pass10', 2);

insert into viviendas (nombre) values
('Casa de centro'),
('Casa de campo'),
('Oficina 1'),
('Oficina 2'),
('Casa de Cordoba'),
('Casa de Jujuy'),
('Casa de Salta'),
('Casa de SanJuan'),
('Casa de playa'),
('Casa en Bariloche');

insert into usuarioXVivienda (usuario_dni, vivienda_id) values
(1001,1),
(1001,2),
(1001,3),
(1002,1),
(1002,2),
(1003,1),
(1003,2),
(1004,2),
(1005,3),
(1006,3);

insert into habitaciones (nombre, id_vivienda) values
('Cocina',1),
('Sala',1),
('Comedor',1),
('Dormitorio',1),
('Lavadero',1),
('Cocina',2),
('Sala',2),
('Comedor',2),
('Dormitorio',2),
('Patio',2),
('Sala 1',3),
('Sala 2',3),
('Baño',3),
('Garage',3);

insert into tipos (nombre) values
('Luz'),
('Cafetera'),
('Camara'),
('Alarma'),
('TV'),
('PC'),
('Puerta'),
('Ventana'),
('Climatizador'),
('Calefactor');

insert into dispositivos (nombre, marca, modelo, estado, id_tipo, id_habitacion) values
('Lampara LED','Philips','X100',true,1,1),
('Cafetera','Xiaomi','MM11',true,2,1),
('Camara IP','Hikvision','C300',false,3,11),
('Alarma Casa','ADT','A400',true,4,10),
('Smart TV','Samsung','S500',true,5,2),
('PC Escritorio','Dell','D600',false,6,7),
('Puerta','Intelbras','P700',true,7,12),
('Ventana Balcon','Genérica','V800',true,8,12),
('Aire Acond.','LG','AC900',false,9,4),
('Calefactor','Bgh','CF1000',true,10,8);

insert into automatizaciones (nombre, id_usuario) values
('Encender luces',1001),
('Apagar luces',1001),
('Activar alarma',1002),
('Desactivar alarma',1002),
('Encender TV',1003),
('Apagar TV',1003),
('Abrir puerta',1001),
('Cerrar puerta',1001),
('Encender calefactor',1002),
('Apagar calefactor',1002);

insert into automatizacionXDispositivo (dispositivo_id, automatizacion_id) values
(1,1),
(1,2),
(4,3),
(4,4),
(5,5),
(5,6),
(7,7),
(7,8),
(10,9),
(10,10);


-- Consultas

select * from roles;
select * from usuarios;
select * from viviendas;
select * from usuarioXVivienda;
select * from habitaciones;
select * from tipos;
select * from dispositivos;
select * from automatizaciones;
select * from automatizacionXDispositivo;


-- Inventario por vivienda (consulta multitabla)
-- Esta consulta muestra los dispositivos que se encuentran en cada vivienda y habitación.
-- Sirve para controlar el inventario y facilitar tareas de mantenimiento y soporte tecnico.
SELECT 
    viviendas.nombre AS vivienda,
    habitaciones.nombre AS habitacion,
    dispositivos.nombre AS dispositivo,
    dispositivos.marca,
    dispositivos.modelo,
    dispositivos.estado
FROM viviendas
JOIN habitaciones ON viviendas.id = habitaciones.id_vivienda
JOIN dispositivos ON habitaciones.id = dispositivos.id_habitacion
ORDER BY viviendas.nombre, habitaciones.nombre;


-- Roles de usuarios (consulta multitabla)
-- Esta consulta muestra el rol asignado a cada usuario.
-- Sirve para gestionar permisos y definir qué acciones puede realizar cada perfil en el sistema.
SELECT 
    u.nombre AS nombre,
    u.apellido,
    r.nombre AS rol
FROM usuarios u
JOIN roles r ON u.rol_id = r.id;


-- USUARIOS POR VIVIENDA (consulta multitabla)
-- Esta consulta muestra qué usuarios están asociados a cada vivienda.
-- Justificacion: es necesaria para identificar que usuarios tienen acceso o estan vinculados
-- a cada vivienda, lo cual permite gestionar permisos y control de dispositivos de manera adecuada.
SELECT 
    v.nombre AS vivienda,
    u.nombre AS usuario,
    u.apellido
FROM viviendas v
JOIN usuarioXVivienda uv ON v.id = uv.vivienda_id
JOIN usuarios u ON uv.usuario_dni = u.dni
ORDER BY v.nombre, u.apellido;


-- AUTOMATIZACION POR USUARIO (consulta multitabla)
-- Esta consulta muestra que automatizaciones ha creado cada usuario.
-- Justificacion: es necesaria para controlar y auditar que usuarios gestionan cada automatización,
-- facilitando el seguimiento de acciones y responsabilidades dentro del sistema.
SELECT 
    automatizaciones.nombre AS automatizacion,
    usuarios.nombre AS usuario,
    usuarios.apellido
FROM automatizaciones
JOIN usuarios ON automatizaciones.id_usuario = usuarios.dni;


-- DISPOSITIVOS APAGADOS (subconsulta)
-- Esta consulta muestra todos los dispositivos que se encuentran apagados.
-- Justificacion: es necesaria para identificar dispositivos inactivos y poder verificar 
-- si alguno de ellos deberia estar encendido, tomando las acciones correspondientes.
SELECT 
    dispositivos.nombre,
    dispositivos.marca,
    dispositivos.modelo
FROM dispositivos
WHERE id IN (
    SELECT id 
    FROM dispositivos 
    WHERE estado = false
);

-- DISPOSITIVOS EN: "Casa de centro" (subconsulta)
-- Esta consulta muestra todos los dispositivos que se encuentran en una vivienda determinada.
-- Justificacion: es necesaria para que el usuario pueda consultar qué dispositivos tiene en su vivienda y gestionarlos correctamente.
SELECT 
    nombre AS dispositivo
FROM dispositivos
WHERE id_habitacion IN (
    SELECT id
    FROM habitaciones
    WHERE id_vivienda = (
        SELECT id 
        FROM viviendas
        WHERE nombre = 'Casa de centro'
    )
);