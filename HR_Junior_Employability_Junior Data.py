# Importar solo lo necesario
import pandas as pd
import os

# ==============================================
# DATOS EXACTOS DE TU ANÁLISIS
# ==============================================

# 1. Comparación según formación previa
datos_formacion = {
    "FormacionPrevia": ["Ninguna", "Curso corto"],
    "TotalCandidatos": [12, 8],
    "Contratados": [11, 4],
    "PorcentajeContratacion": [91.67, 50.00],
    "TiempoPromedioMeses": [2, 5]
}

# 2. Rendimiento según habilidad principal
datos_habilidades = {
    "HabilidadPrincipal": [
        "Motivación y aprendizaje rápido",
        "Enfoque y resolución de problemas",
        "Comunicación y responsabilidad",
        "Conocimientos técnicos básicos"
    ],
    "TotalCandidatos": [4, 4, 4, 8],
    "Contratados": [4, 4, 3, 4],
    "PorcentajeContratacion": [100.00, 100.00, 75.00, 50.00],
    "TiempoPromedioMeses": [2, 3, 3, 5]
}

# 3. Perfil de rechazados
datos_rechazados = {
    "FormacionPrevia": ["Curso corto", "Ninguna"],
    "HabilidadPrincipal": [
        "Conocimientos técnicos básicos",
        "Comunicación y responsabilidad"
    ],
    "TotalRechazados": [4, 1]
}

# ==============================================
# PROCESAMIENTO Y LIMPIEZA DE DATOS
# ==============================================
print("📋 INICIANDO PROCESO DE ANÁLISIS...")
print("-" * 80)

# Crear tablas ordenadas
df_formacion = pd.DataFrame(datos_formacion)
df_habilidades = pd.DataFrame(datos_habilidades)
df_rechazados = pd.DataFrame(datos_rechazados)

# LIMPIEZA Y ESTANDARIZACIÓN
df_formacion["PorcentajeContratacion"] = df_formacion["PorcentajeContratacion"].round(2)
df_habilidades["PorcentajeContratacion"] = df_habilidades["PorcentajeContratacion"].round(2)

# Ordenar por valores más importantes
df_formacion = df_formacion.sort_values(by="PorcentajeContratacion", ascending=False)
df_habilidades = df_habilidades.sort_values(by=["PorcentajeContratacion", "TiempoPromedioMeses"], ascending=[False, True])
df_rechazados = df_rechazados.sort_values(by="TotalRechazados", ascending=False)

# Mostrar resultados limpios
print("\n✅ 1. ANÁLISIS: FORMACIÓN VS ÉXITO")
print(df_formacion)
print("-" * 80)

print("\n✅ 2. ANÁLISIS: HABILIDADES VS ÉXITO")
print(df_habilidades)
print("-" * 80)

print("\n✅ 3. ANÁLISIS: PERFIL DE RECHAZADOS")
print(df_rechazados)
print("-" * 80)

# ==============================================
# EXPORTACIÓN A EXCEL - RUTA CORREGIDA PARA TU COMPUTADORA
# ==============================================
# Ruta exacta basada en tus carpetas de OneDrive
ruta_archivo = r'C:\Users\contr\OneDrive\Documentos\Resultados_Analisis_Completo.xlsx'

try:
    with pd.ExcelWriter(ruta_archivo, engine='openpyxl') as escritor:
        df_formacion.to_excel(escritor, sheet_name="1_Formacion_vs_Exito", index=False)
        df_habilidades.to_excel(escritor, sheet_name="2_Habilidades_vs_Exito", index=False)
        df_rechazados.to_excel(escritor, sheet_name="3_Perfil_Rechazados", index=False)
    
    print(f"\n💾 ARCHIVO EXCEL GENERADO CON ÉXITO:")
    print(f"📂 Ubicación: {ruta_archivo}")
    print("\n🎉 ¡PROCESO COMPLETADO AL 100%!")
    print("\n📌 LO QUE SE LOGRÓ:")
    print("✅ Limpieza y estandarización de datos")
    print("✅ Ordenamiento y clasificación de información")
    print("✅ Análisis y extracción de patrones clave")
    print("✅ Exportación automática a Excel")
except Exception as e:
    print(f"\n❌ ERROR AL EXPORTAR A EXCEL: {e}")
    
    # ÚLTIMA OPCIÓN INFALIBLE: Guardar en la misma carpeta donde tienes el código
    ruta_actual = os.path.dirname(os.path.abspath(__file__))
    ruta_final = os.path.join(ruta_actual, 'Resultados_Analisis_Completo.xlsx')
    
    try:
        with pd.ExcelWriter(ruta_final, engine='openpyxl') as escritor:
            df_formacion.to_excel(escritor, sheet_name="1_Formacion_vs_Exito", index=False)
            df_habilidades.to_excel(escritor, sheet_name="2_Habilidades_vs_Exito", index=False)
            df_rechazados.to_excel(escritor, sheet_name="3_Perfil_Rechazados", index=False)
        
        print(f"\n💾 ARCHIVO GUARDADO EN LA CARPETA DEL CÓDIGO:")
        print(f"📂 Ubicación: {ruta_final}")
    except Exception as e2:
        print(f"\n❌ NO SE PUDO GUARDAR: {e2}")