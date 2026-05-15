-- Crear la base de datos
CREATE DATABASE AnalisisEmpleabilidad;
GO

-- Usar la base de datos recién creada
USE AnalisisEmpleabilidad;
GO

-- Crear la tabla con los datos del ejercicio
CREATE TABLE DatosCandidatos (
    ID INT PRIMARY KEY,
    TiempoConseguidoMeses INT,
    HabilidadPrincipal VARCHAR(100),
    FormacionPrevia VARCHAR(50),
    ResultadoFinal VARCHAR(50)
);
GO
INSERT INTO DatosCandidatos (ID, TiempoConseguidoMeses, HabilidadPrincipal, FormacionPrevia, ResultadoFinal)
VALUES
(1, 2, 'Motivación y aprendizaje rápido', 'Ninguna', 'Contratado'),
(2, 5, 'Conocimientos técnicos básicos', 'Curso corto', 'Contratado'),
(3, 3, 'Enfoque y resolución de problemas', 'Ninguna', 'Contratado'),
(4, 6, 'Conocimientos técnicos básicos', 'Curso corto', 'Rechazado'),
(5, 2, 'Comunicación y responsabilidad', 'Ninguna', 'Contratado'),
(6, 4, 'Conocimientos técnicos básicos', 'Curso corto', 'Contratado'),
(7, 3, 'Motivación y aprendizaje rápido', 'Ninguna', 'Contratado'),
(8, 7, 'Conocimientos técnicos básicos', 'Curso corto', 'Rechazado'),
(9, 2, 'Enfoque y resolución de problemas', 'Ninguna', 'Contratado'),
(10, 5, 'Comunicación y responsabilidad', 'Ninguna', 'Contratado'),
(11, 4, 'Conocimientos técnicos básicos', 'Curso corto', 'Rechazado'),
(12, 2, 'Motivación y aprendizaje rápido', 'Ninguna', 'Contratado'),
(13, 6, 'Conocimientos técnicos básicos', 'Curso corto', 'Contratado'),
(14, 3, 'Enfoque y resolución de problemas', 'Ninguna', 'Contratado'),
(15, 5, 'Comunicación y responsabilidad', 'Ninguna', 'Rechazado'),
(16, 3, 'Conocimientos técnicos básicos', 'Curso corto', 'Contratado'),
(17, 2, 'Motivación y aprendizaje rápido', 'Ninguna', 'Contratado'),
(18, 4, 'Enfoque y resolución de problemas', 'Ninguna', 'Contratado'),
(19, 6, 'Conocimientos técnicos básicos', 'Curso corto', 'Rechazado'),
(20, 2, 'Comunicación y responsabilidad', 'Ninguna', 'Contratado');
GO
--Comparación de contratación según formación previa
SELECT 
    FormacionPrevia,
    COUNT(*) AS TotalCandidatos,
    SUM(CASE WHEN ResultadoFinal = 'Contratado' THEN 1 ELSE 0 END) AS Contratados,
    ROUND((SUM(CASE WHEN ResultadoFinal = 'Contratado' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS PorcentajeContratacion,
    ROUND(AVG(TiempoConseguidoMeses), 2) AS TiempoPromedioMeses
FROM DatosCandidatos
GROUP BY FormacionPrevia
ORDER BY PorcentajeContratacion DESC;
--Rendimiento según habilidad principal
SELECT 
    HabilidadPrincipal,
    COUNT(*) AS TotalCandidatos,
    SUM(CASE WHEN ResultadoFinal = 'Contratado' THEN 1 ELSE 0 END) AS Contratados,
    ROUND((SUM(CASE WHEN ResultadoFinal = 'Contratado' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS PorcentajeContratacion,
    ROUND(AVG(TiempoConseguidoMeses), 2) AS TiempoPromedioMeses
FROM DatosCandidatos
GROUP BY HabilidadPrincipal
ORDER BY PorcentajeContratacion DESC, TiempoPromedioMeses ASC;
--Perfil de los rechazados
SELECT 
    FormacionPrevia,
    HabilidadPrincipal,
    COUNT(*) AS TotalRechazados
FROM DatosCandidatos
WHERE ResultadoFinal = 'Rechazado'
GROUP BY FormacionPrevia, HabilidadPrincipal
ORDER BY TotalRechazados DESC;