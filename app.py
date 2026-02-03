import streamlit as st
import os
from pathlib import Path
import zipfile
import io
from converter import (
    convert_py_to_txt,
    analyze_code_statistics,
    generate_markdown,
    generate_html,
    generate_pdf,
    generate_tree_structure,
    detect_todos,
    analyze_complexity,
    check_pep8,
    detect_security_issues,
    generate_dependency_graph,
    compare_files,
    extract_functions_classes,
    minify_code,
    obfuscate_sensitive_data
)

# Configuración de la página
st.set_page_config(
    page_title="Python to Text Converter Pro",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para fondo claro y texto en negrita
st.markdown("""
    <style>
    /* Fondo claro */
    .main {
        background-color: #f8f9fa;
    }
    
    /* Sidebar con fondo claro */
    [data-testid="stSidebar"] {
        background-color: #e9ecef;
    }
    
    /* Todos los textos en negrita */
    body, p, div, span, label, h1, h2, h3, h4, h5, h6 {
        font-weight: bold !important;
    }
    
    /* Títulos más destacados */
    h1, h2, h3 {
        color: #212529;
        font-weight: 900 !important;
    }
    
    /* Botones más visibles */
    .stButton>button {
        font-weight: bold;
        border: 2px solid #495057;
    }
    
    /* Texto en áreas de código */
    code {
        background-color: #e9ecef;
        color: #212529;
        font-weight: bold;
    }
    
    /* Mejorar contraste de selectbox */
    .stSelectbox label {
        color: #212529;
        font-weight: bold;
    }
    
    /* Cajas de información */
    .stAlert {
        background-color: #ffffff;
        border: 2px solid #495057;
    }
    </style>
""", unsafe_allow_html=True)

# Inicializar session state
if 'uploaded_files' not in st.session_state:
    st.session_state.uploaded_files = []
if 'converted_content' not in st.session_state:
    st.session_state.converted_content = ""

# Título principal
st.title("🐍 Python to Text Converter Pro")
st.markdown("**Conversor avanzado de archivos Python con más de 25 funcionalidades**")

# Sidebar con categorías
st.sidebar.title("📋 Categorías")
st.sidebar.markdown("---")

categoria = st.sidebar.radio(
    "**Selecciona una categoría:**",
    [
        "🏠 Conversión Básica",
        "📊 Análisis y Estadísticas",
        "🎨 Formatos de Salida",
        "🔍 Filtros y Procesamiento",
        "📐 Visualización y Estructura",
        "🔄 Comparación y Versionado",
        "✅ Mejoras de Calidad",
        "⚙️ Personalización"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("**💡 Tip:** Sube tus archivos .py y selecciona las funcionalidades que necesites.")

# ==================== CONVERSIÓN BÁSICA ====================
if categoria == "🏠 Conversión Básica":
    st.header("Conversión Básica de Python a Texto")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("**Subir Archivos Python**")
        uploaded_files = st.file_uploader(
            "**Arrastra o selecciona archivos .py**",
            type=['py'],
            accept_multiple_files=True,
            key="basic_upload"
        )
    
    with col2:
        st.subheader("**Opciones**")
        preserve_indentation = st.checkbox("**Preservar indentación**", value=True)
        include_comments = st.checkbox("**Incluir comentarios**", value=True)
        add_line_numbers = st.checkbox("**Numerar líneas**", value=False)
        add_metadata = st.checkbox("**Agregar metadatos**", value=True)
    
    if uploaded_files:
        st.success(f"**✅ {len(uploaded_files)} archivo(s) cargado(s)**")
        
        if st.button("**🔄 Convertir Archivos**", key="convert_basic"):
            with st.spinner("**Convirtiendo archivos...**"):
                result = convert_py_to_txt(
                    uploaded_files,
                    preserve_indentation=preserve_indentation,
                    include_comments=include_comments,
                    add_line_numbers=add_line_numbers,
                    add_metadata=add_metadata
                )
                
                st.session_state.converted_content = result
                
                st.text_area("**📄 Contenido Convertido:**", result, height=400)
                
                # Botón de descarga
                st.download_button(
                    label="**⬇️ Descargar como .txt**",
                    data=result,
                    file_name="converted_code.txt",
                    mime="text/plain"
                )

# ==================== ANÁLISIS Y ESTADÍSTICAS ====================
elif categoria == "📊 Análisis y Estadísticas":
    st.header("Análisis y Estadísticas de Código")
    
    uploaded_files = st.file_uploader(
        "**Subir archivos Python para analizar**",
        type=['py'],
        accept_multiple_files=True,
        key="stats_upload"
    )
    
    if uploaded_files:
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "**📈 Estadísticas Generales**",
            "**🔍 TODOs y FIXMEs**",
            "**🧮 Complejidad**",
            "**📦 Dependencias**",
            "**🔐 Seguridad**"
        ])
        
        with tab1:
            st.subheader("**Estadísticas del Código**")
            if st.button("**Analizar Estadísticas**", key="analyze_stats"):
                stats = analyze_code_statistics(uploaded_files)
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("**Líneas Totales**", stats['total_lines'])
                with col2:
                    st.metric("**Funciones**", stats['functions'])
                with col3:
                    st.metric("**Clases**", stats['classes'])
                with col4:
                    st.metric("**Archivos**", stats['files'])
                
                st.json(stats)
        
        with tab2:
            st.subheader("**Detectar TODOs, FIXMEs y Notas**")
            if st.button("**Buscar Anotaciones**", key="find_todos"):
                todos = detect_todos(uploaded_files)
                if todos:
                    for item in todos:
                        st.warning(f"**{item['type']}** en `{item['file']}` línea {item['line']}: {item['text']}")
                else:
                    st.success("**✅ No se encontraron TODOs o FIXMEs**")
        
        with tab3:
            st.subheader("**Análisis de Complejidad Ciclomática**")
            if st.button("**Analizar Complejidad**", key="analyze_complex"):
                complexity = analyze_complexity(uploaded_files)
                st.json(complexity)
                
                if complexity['high_complexity_functions']:
                    st.warning("**⚠️ Funciones con alta complejidad detectadas:**")
                    for func in complexity['high_complexity_functions']:
                        st.code(f"{func['name']}: {func['complexity']}")
        
        with tab4:
            st.subheader("**Mapa de Dependencias**")
            if st.button("**Generar Gráfico**", key="gen_dependencies"):
                deps = generate_dependency_graph(uploaded_files)
                st.write("**Imports detectados:**")
                st.json(deps)
        
        with tab5:
            st.subheader("**Análisis de Seguridad Básico**")
            if st.button("**Verificar Seguridad**", key="check_security"):
                issues = detect_security_issues(uploaded_files)
                if issues:
                    st.error(f"**⚠️ {len(issues)} problema(s) de seguridad detectado(s)**")
                    for issue in issues:
                        st.warning(f"**{issue['severity']}** en `{issue['file']}`: {issue['description']}")
                else:
                    st.success("**✅ No se detectaron problemas de seguridad obvios**")

# ==================== FORMATOS DE SALIDA ====================
elif categoria == "🎨 Formatos de Salida":
    st.header("Exportar en Diferentes Formatos")
    
    uploaded_files = st.file_uploader(
        "**Subir archivos Python**",
        type=['py'],
        accept_multiple_files=True,
        key="format_upload"
    )
    
    if uploaded_files:
        formato = st.selectbox(
            "**Selecciona el formato de salida:**",
            ["📝 Texto Plano (.txt)", "📄 Markdown (.md)", "🌐 HTML", "📕 PDF", "🗂️ JSON"]
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            syntax_highlighting = st.checkbox("**Syntax highlighting**", value=True)
        with col2:
            include_toc = st.checkbox("**Incluir tabla de contenidos**", value=True)
        
        if st.button("**🚀 Generar Archivo**", key="generate_format"):
            with st.spinner("**Generando archivo...**"):
                if formato == "📝 Texto Plano (.txt)":
                    output = convert_py_to_txt(uploaded_files)
                    st.download_button("**⬇️ Descargar TXT**", output, "code.txt", "text/plain")
                
                elif formato == "📄 Markdown (.md)":
                    output = generate_markdown(uploaded_files, syntax_highlighting, include_toc)
                    st.markdown("**Vista previa:**")
                    st.markdown(output)
                    st.download_button("**⬇️ Descargar Markdown**", output, "code.md", "text/markdown")
                
                elif formato == "🌐 HTML":
                    output = generate_html(uploaded_files, syntax_highlighting)
                    st.components.v1.html(output, height=600, scrolling=True)
                    st.download_button("**⬇️ Descargar HTML**", output, "code.html", "text/html")
                
                elif formato == "📕 PDF":
                    output = generate_pdf(uploaded_files)
                    st.download_button("**⬇️ Descargar PDF**", output, "code.pdf", "application/pdf")
                
                elif formato == "🗂️ JSON":
                    stats = analyze_code_statistics(uploaded_files)
                    import json
                    output = json.dumps(stats, indent=2)
                    st.json(stats)
                    st.download_button("**⬇️ Descargar JSON**", output, "metadata.json", "application/json")

# ==================== FILTROS Y PROCESAMIENTO ====================
elif categoria == "🔍 Filtros y Procesamiento":
    st.header("Filtros y Procesamiento de Código")
    
    uploaded_files = st.file_uploader(
        "**Subir archivos Python**",
        type=['py'],
        accept_multiple_files=True,
        key="filter_upload"
    )
    
    if uploaded_files:
        tab1, tab2, tab3, tab4 = st.tabs([
            "**✂️ Extraer Elementos**",
            "**🔒 Ofuscar Datos**",
            "**📦 Minificar**",
            "**🎯 Filtrar Archivos**"
        ])
        
        with tab1:
            st.subheader("**Extraer Funciones y Clases Específicas**")
            element_name = st.text_input("**Nombre del elemento a extraer:**")
            if st.button("**Extraer**", key="extract_elem") and element_name:
                result = extract_functions_classes(uploaded_files, element_name)
                st.code(result, language="python")
        
        with tab2:
            st.subheader("**Ofuscar Información Sensible**")
            st.info("**Detecta y oculta API keys, passwords, tokens, etc.**")
            if st.button("**Ofuscar Datos Sensibles**", key="obfuscate"):
                result = obfuscate_sensitive_data(uploaded_files)
                st.code(result, language="python")
                st.download_button("**⬇️ Descargar Código Ofuscado**", result, "obfuscated.py")
        
        with tab3:
            st.subheader("**Minificar Código**")
            remove_comments = st.checkbox("**Eliminar comentarios**", value=True)
            remove_docstrings = st.checkbox("**Eliminar docstrings**", value=False)
            remove_blank_lines = st.checkbox("**Eliminar líneas vacías**", value=True)
            
            if st.button("**Minificar**", key="minify"):
                result = minify_code(uploaded_files, remove_comments, remove_docstrings, remove_blank_lines)
                st.code(result, language="python")
                st.download_button("**⬇️ Descargar Código Minificado**", result, "minified.py")
        
        with tab4:
            st.subheader("**Filtrar Archivos**")
            pattern = st.text_input("**Patrón de búsqueda (ej: test_*.py):**")
            exclude_tests = st.checkbox("**Excluir archivos de prueba**", value=False)
            exclude_init = st.checkbox("**Excluir __init__.py**", value=False)
            
            st.info(f"**{len(uploaded_files)} archivos cargados**")

# ==================== VISUALIZACIÓN Y ESTRUCTURA ====================
elif categoria == "📐 Visualización y Estructura":
    st.header("Visualización y Estructura del Proyecto")
    
    uploaded_files = st.file_uploader(
        "**Subir archivos Python**",
        type=['py'],
        accept_multiple_files=True,
        key="viz_upload"
    )
    
    if uploaded_files:
        tab1, tab2, tab3 = st.tabs([
            "**🌳 Árbol de Directorios**",
            "**🔗 Mapa de Dependencias**",
            "**📊 Diagrama de Clases**"
        ])
        
        with tab1:
            st.subheader("**Estructura de Árbol ASCII**")
            if st.button("**Generar Árbol**", key="gen_tree"):
                tree = generate_tree_structure(uploaded_files)
                st.code(tree)
                st.download_button("**⬇️ Descargar Estructura**", tree, "tree.txt")
        
        with tab2:
            st.subheader("**Mapa de Dependencias entre Módulos**")
            if st.button("**Generar Mapa**", key="gen_dep_map"):
                deps = generate_dependency_graph(uploaded_files)
                st.json(deps)
                
                # Visualización simple
                st.write("**Gráfico de dependencias:**")
                for file, imports in deps.items():
                    st.write(f"**📄 {file}**")
                    for imp in imports:
                        st.write(f"  └─ {imp}")
        
        with tab3:
            st.subheader("**Diagrama de Clases (simplificado)**")
            st.info("**Muestra las clases y sus relaciones**")
            if st.button("**Generar Diagrama**", key="gen_class_diagram"):
                stats = analyze_code_statistics(uploaded_files)
                st.write("**Clases detectadas:**")
                for cls in stats.get('class_list', []):
                    st.write(f"**🔷 {cls}**")

# ==================== COMPARACIÓN Y VERSIONADO ====================
elif categoria == "🔄 Comparación y Versionado":
    st.header("Comparación y Control de Versiones")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("**Archivo Original**")
        file1 = st.file_uploader("**Subir primera versión**", type=['py'], key="compare1")
    
    with col2:
        st.subheader("**Archivo Modificado**")
        file2 = st.file_uploader("**Subir segunda versión**", type=['py'], key="compare2")
    
    if file1 and file2:
        if st.button("**🔍 Comparar Archivos**", key="compare_files"):
            diff = compare_files(file1, file2)
            
            st.subheader("**Diferencias Detectadas:**")
            st.code(diff, language="diff")
            
            st.download_button("**⬇️ Descargar Diferencias**", diff, "differences.diff")

# ==================== MEJORAS DE CALIDAD ====================
elif categoria == "✅ Mejoras de Calidad":
    st.header("Análisis de Calidad de Código")
    
    uploaded_files = st.file_uploader(
        "**Subir archivos Python**",
        type=['py'],
        accept_multiple_files=True,
        key="quality_upload"
    )
    
    if uploaded_files:
        tab1, tab2, tab3 = st.tabs([
            "**📏 PEP 8**",
            "**🔐 Seguridad**",
            "**💡 Sugerencias**"
        ])
        
        with tab1:
            st.subheader("**Verificar Conformidad con PEP 8**")
            if st.button("**Verificar PEP 8**", key="check_pep8"):
                issues = check_pep8(uploaded_files)
                
                if issues:
                    st.warning(f"**⚠️ {len(issues)} problema(s) de estilo encontrado(s)**")
                    for issue in issues:
                        st.code(f"{issue['file']}:{issue['line']} - {issue['message']}")
                else:
                    st.success("**✅ Código conforme a PEP 8**")
        
        with tab2:
            st.subheader("**Análisis de Seguridad**")
            if st.button("**Escanear Seguridad**", key="scan_security"):
                issues = detect_security_issues(uploaded_files)
                
                if issues:
                    for issue in issues:
                        if issue['severity'] == 'HIGH':
                            st.error(f"**🔴 ALTO:** {issue['description']}")
                        elif issue['severity'] == 'MEDIUM':
                            st.warning(f"**🟡 MEDIO:** {issue['description']}")
                        else:
                            st.info(f"**🔵 BAJO:** {issue['description']}")
                else:
                    st.success("**✅ No se encontraron problemas de seguridad**")
        
        with tab3:
            st.subheader("**Sugerencias de Mejora**")
            st.info("**Análisis automático del código para sugerir mejoras**")
            if st.button("**Generar Sugerencias**", key="gen_suggestions"):
                complexity = analyze_complexity(uploaded_files)
                
                st.write("**💡 Sugerencias:**")
                
                if complexity.get('high_complexity_functions'):
                    st.warning("**Funciones con alta complejidad - considera refactorizar:**")
                    for func in complexity['high_complexity_functions']:
                        st.write(f"- `{func['name']}` (complejidad: {func['complexity']})")
                
                st.success("**Recomendaciones generales:**")
                st.write("- ✅ Agregar docstrings a funciones sin documentar")
                st.write("- ✅ Considerar type hints para mejor legibilidad")
                st.write("- ✅ Dividir funciones complejas en funciones más pequeñas")

# ==================== PERSONALIZACIÓN ====================
elif categoria == "⚙️ Personalización":
    st.header("Configuración y Personalización")
    
    st.subheader("**Plantillas Personalizadas**")
    
    template_choice = st.selectbox(
        "**Selecciona una plantilla:**",
        ["Estándar", "Minimalista", "Documentación", "Portfolio", "Académico"]
    )
    
    st.subheader("**Tema de Colores (para HTML)**")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        bg_color = st.color_picker("**Color de fondo**", "#FFFFFF")
    with col2:
        text_color = st.color_picker("**Color de texto**", "#000000")
    with col3:
        accent_color = st.color_picker("**Color de acento**", "#007BFF")
    
    st.subheader("**Configuración de Exportación**")
    
    default_format = st.selectbox(
        "**Formato predeterminado:**",
        ["TXT", "Markdown", "HTML", "PDF"]
    )
    
    auto_download = st.checkbox("**Descarga automática al convertir**", value=False)
    
    include_header = st.checkbox("**Incluir encabezado personalizado**", value=True)
    
    if include_header:
        custom_header = st.text_area(
            "**Texto del encabezado:**",
            "Generado con Python to Text Converter Pro"
        )
    
    st.subheader("**Guardar Configuración**")
    
    config_name = st.text_input("**Nombre del perfil:**")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("**💾 Guardar Perfil**", key="save_config"):
            st.success(f"**✅ Perfil '{config_name}' guardado**")
    
    with col2:
        if st.button("**🔄 Restaurar Configuración**", key="reset_config"):
            st.info("**Configuración restaurada a valores predeterminados**")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #495057;'>
        <p><strong>🐍 Python to Text Converter Pro v1.0</strong></p>
        <p><strong>Desarrollado con ❤️ usando Streamlit</strong></p>
    </div>
""", unsafe_allow_html=True)
