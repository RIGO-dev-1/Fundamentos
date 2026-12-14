-- 1. Productos con precio mayor a 400, del más caro al más barato.
SELECT * 
FROM productos 
WHERE precio > 400
ORDER BY precio DESC;

-- 2. Cuántos clientes hay por ciudad.
SELECT ciudad, COUNT(*) AS 'Clientes por ciudad' 
FROM clientes 
GROUP BY ciudad 
ORDER BY COUNT(*) DESC;

-- 3. Nombre del cliente y fecha de cada pedido (JOIN).
SELECT c.nombre, p.fecha FROM clientes as c
JOIN pedidos AS p ON p.cliente_id = c.id;

-- 4. Clientes que nunca han hecho un pedido (LEFT JOIN).
SELECT c.nombre, p.fecha 
FROM clientes as c
LEFT JOIN pedidos AS p 
    ON p.cliente_id = c.id
WHERE p.id IS NULL;

-- 5. Total en pesos de cada pedido (precio × cantidad une 3 tablas y usa GROUP BY).
SELECT de.pedido_id, SUM(p.precio * de.cantidad) AS 'Total'
FROM productos AS p
JOIN detalle_pedidos AS de ON de.producto_id = p.id
JOIN pedidos AS pe ON de.pedido_id = pe.id
GROUP BY de.pedido_id;

-- 6. Ingresos totales, contando solo pedidos entregados.
SELECT SUM(p.precio * de.cantidad) as 'Ingresos totales'
FROM productos AS p
JOIN detalle_pedidos AS de ON de.producto_id = p.id
JOIN pedidos AS pe ON de.pedido_id = pe.id
WHERE pe.estado = 'entregado';

-- 7. El producto más vendido por unidades.
SELECT p.nombre, SUM(de.cantidad)
FROM productos AS p
JOIN detalle_pedidos AS de ON de.producto_id = p.id
JOIN pedidos AS pe ON de.pedido_id = pe.id
GROUP BY p.nombre
ORDER BY SUM(de.cantidad) DESC
LIMIT 1;

-- 8. Clientes con más de un pedido (HAVING).
SELECT c.nombre, COUNT(pe.id)
FROM clientes AS c
JOIN pedidos AS pe ON pe.cliente_id = c.id
GROUP BY c.nombre
HAVING COUNT(pe.id) > 1
ORDER BY COUNT(pe.id) DESC;

-- 9. Productos que nunca se han vendido.
SELECT p.nombre AS 'Productos sin ventas'
FROM productos AS p
LEFT JOIN detalle_pedidos AS pe 
    ON pe.producto_id = p.id
WHERE pe.id IS NULL;


-- 10. Productos sin stock que están en pedidos pendientes.
SELECT p.nombre AS 'Productos sin stock en pedidos pendientes'
FROM productos AS p
JOIN detalle_pedidos AS de ON de.producto_id = p.id
JOIN pedidos AS pe ON pe.id = de.pedido_id
WHERE p.stock = 0 AND pe.estado = 'pendiente';
