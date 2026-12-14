CREATE TABLE clientes (
    id INTEGER PRIMARY KEY, 
    nombre TEXT, 
    ciudad TEXT
);
CREATE TABLE productos (
    id INTEGER PRIMARY KEY, 
    nombre TEXT, 
    categoria TEXT, 
    precio REAL, 
    stock INTEGER
);
CREATE TABLE pedidos (
    id INTEGER PRIMARY KEY, 
    cliente_id INTEGER, 
    fecha TEXT, 
    estado TEXT,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
);
CREATE TABLE detalle_pedidos (
    id INTEGER PRIMARY KEY, 
    pedido_id INTEGER, 
    producto_id INTEGER, 
    cantidad INTEGER,
    FOREIGN KEY (pedido_id) REFERENCES pedidos(id),
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

INSERT INTO clientes VALUES (1,'Ana','Guadalajara'),(2,'Luis','Zapopan'),(3,'Marta','Monterrey'),(4,'Pedro','Guadalajara'),(5,'Sofía','CDMX');
INSERT INTO productos VALUES (1,'Teclado','Periféricos',450,30),(2,'Mouse','Periféricos',250,50),(3,'Monitor','Pantallas',3200,8),
  (4,'Laptop','Cómputo',15000,5),(5,'Cable HDMI','Accesorios',120,100),(6,'Webcam','Periféricos',800,0),(7,'Audífonos','Accesorios',600,15);
INSERT INTO pedidos VALUES (1,1,'2026-11-01','entregado'),(2,1,'2026-11-15','entregado'),(3,2,'2026-11-20','pendiente'),
  (4,3,'2026-11-22','cancelado'),(5,4,'2026-12-01','pendiente'),(6,2,'2026-12-03','entregado');
INSERT INTO detalle_pedidos VALUES (1,1,1,1),(2,1,2,2),(3,2,3,1),(4,3,4,1),(5,3,5,3),(6,4,2,1),(7,5,6,1),(8,5,5,2),(9,6,1,2),(10,6,3,1);
