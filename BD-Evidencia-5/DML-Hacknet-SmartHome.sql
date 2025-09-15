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



select * from roles;
select * from usuarios;
select * from viviendas;
select * from usuarioXVivienda;
select * from habitaciones;
select * from tipos;
select * from dispositivos;
select * from automatizaciones;
select * from automatizacionXDispositivo;
