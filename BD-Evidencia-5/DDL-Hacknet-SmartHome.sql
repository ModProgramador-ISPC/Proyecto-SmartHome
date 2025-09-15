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
