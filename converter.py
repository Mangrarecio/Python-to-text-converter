"""
Módulo de conversión y análisis de código Python
Contiene todas las funcionalidades del conversor
"""

import ast
import re
import os
from datetime import datetime
from typing import List, Dict, Any
import io


def convert_py_to_txt(files, preserve_indentation=True, include_comments=True, 
                      add_line_numbers=False, add_metadata=True):
    """
    Convierte archivos Python a texto plano
    """
    result = []
    
    if add_metadata:
        result.append("=" * 80)
        result.append("CONVERSIÓN DE ARCHIVOS PYTHON A TEXTO")
        result.append(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        result.append(f"Total de archivos: {len(files)}")
        result.append("=" * 80)
        result.append("\n")
    
    for idx, file in enumerate(files, 1):
        content = file.read().decode('utf-8')
        
        result.append(f"\n{'=' * 80}")
        result.append(f"ARCHIVO {idx}: {file.name}")
        result.append(f"Líneas: {len(content.splitlines())}")
        result.append(f"{'=' * 80}\n")
        
        lines = content.splitlines()
        
        for line_num, line in enumerate(lines, 1):
            # Filtrar comentarios si es necesario
            if not include_comments and line.strip().startswith('#'):
                continue
            
            # Preservar o no la indentación
            if not preserve_indentation:
                line = line.lstrip()
            
            # Agregar números de línea
            if add_line_numbers:
                result.append(f"{line_num:4d} | {line}")
            else:
                result.append(line)
        
        result.append("\n")
    
    return "\n".join(result)


def analyze_code_statistics(files):
    """
    Analiza estadísticas del código Python
    """
    stats = {
        'total_lines': 0,
        'code_lines': 0,
        'comment_lines': 0,
        'blank_lines': 0,
        'functions': 0,
        'classes': 0,
        'imports': 0,
        'files': len(files),
        'function_list': [],
        'class_list': [],
        'average_function_length': 0,
        'longest_function': None,
        'docstring_coverage': 0
    }
    
    function_lengths = []
    functions_with_docstrings = 0
    
    for file in files:
        content = file.read().decode('utf-8')
        lines = content.splitlines()
        
        stats['total_lines'] += len(lines)
        
        for line in lines:
            stripped = line.strip()
            if not stripped:
                stats['blank_lines'] += 1
            elif stripped.startswith('#'):
                stats['comment_lines'] += 1
            else:
                stats['code_lines'] += 1
            
            if stripped.startswith('import ') or stripped.startswith('from '):
                stats['imports'] += 1
        
        # Análisis AST
        try:
            tree = ast.parse(content)
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    stats['functions'] += 1
                    stats['function_list'].append(node.name)
                    
                    # Calcular longitud de función
                    func_length = node.end_lineno - node.lineno if hasattr(node, 'end_lineno') else 0
                    function_lengths.append(func_length)
                    
                    # Verificar docstring
                    if ast.get_docstring(node):
                        functions_with_docstrings += 1
                    
                    # Función más larga
                    if stats['longest_function'] is None or func_length > stats['longest_function'][1]:
                        stats['longest_function'] = (node.name, func_length)
                
                elif isinstance(node, ast.ClassDef):
                    stats['classes'] += 1
                    stats['class_list'].append(node.name)
        
        except SyntaxError:
            pass
        
        # Reset file pointer
        file.seek(0)
    
    # Calcular promedios
    if function_lengths:
        stats['average_function_length'] = sum(function_lengths) / len(function_lengths)
    
    if stats['functions'] > 0:
        stats['docstring_coverage'] = (functions_with_docstrings / stats['functions']) * 100
    
    return stats


def generate_markdown(files, syntax_highlighting=True, include_toc=True):
    """
    Genera salida en formato Markdown
    """
    output = []
    
    output.append("# Conversión de Código Python\n")
    output.append(f"**Generado:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    output.append("---\n")
    
    if include_toc:
        output.append("## Tabla de Contenidos\n")
        for idx, file in enumerate(files, 1):
            output.append(f"{idx}. [{file.name}](#{file.name.replace('.', '').replace('_', '-')})")
        output.append("\n---\n")
    
    for file in files:
        content = file.read().decode('utf-8')
        
        output.append(f"\n## {file.name}\n")
        
        if syntax_highlighting:
            output.append("```python")
            output.append(content)
            output.append("```\n")
        else:
            output.append(content)
            output.append("\n")
        
        file.seek(0)
    
    return "\n".join(output)


def generate_html(files, syntax_highlighting=True):
    """
    Genera salida en formato HTML con estilos
    """
    html = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Código Python Convertido</title>
        <style>
            body {
                font-family: 'Courier New', monospace;
                background-color: #f5f5f5;
                color: #333;
                font-weight: bold;
                margin: 20px;
                line-height: 1.6;
            }
            .container {
                max-width: 1200px;
                margin: 0 auto;
                background-color: white;
                padding: 30px;
                border-radius: 8px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            h1 {
                color: #2c3e50;
                border-bottom: 3px solid #3498db;
                padding-bottom: 10px;
            }
            h2 {
                color: #34495e;
                margin-top: 30px;
                background-color: #ecf0f1;
                padding: 10px;
                border-left: 4px solid #3498db;
            }
            pre {
                background-color: #282c34;
                color: #abb2bf;
                padding: 20px;
                border-radius: 5px;
                overflow-x: auto;
                font-weight: bold;
            }
            code {
                font-family: 'Courier New', monospace;
                font-weight: bold;
            }
            .metadata {
                background-color: #e8f4f8;
                padding: 15px;
                border-left: 4px solid #3498db;
                margin-bottom: 20px;
                font-weight: bold;
            }
            .keyword { color: #c678dd; }
            .string { color: #98c379; }
            .comment { color: #5c6370; font-style: italic; }
            .function { color: #61afef; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🐍 Código Python Convertido</h1>
            <div class="metadata">
                <strong>Fecha de generación:</strong> """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """<br>
                <strong>Total de archivos:</strong> """ + str(len(files)) + """
            </div>
    """
    
    for file in files:
        content = file.read().decode('utf-8')
        
        html += f"\n<h2>📄 {file.name}</h2>\n"
        
        if syntax_highlighting:
            # Resaltado básico de sintaxis
            content_highlighted = content
            content_highlighted = re.sub(r'\b(def|class|import|from|if|else|elif|for|while|return|try|except|with|as)\b', 
                                        r'<span class="keyword">\1</span>', content_highlighted)
            content_highlighted = re.sub(r'(["\'])(?:(?=(\\?))\2.)*?\1', 
                                        r'<span class="string">\g<0></span>', content_highlighted)
            content_highlighted = re.sub(r'#.*$', 
                                        r'<span class="comment">\g<0></span>', content_highlighted, flags=re.MULTILINE)
            
            html += f"<pre><code>{content_highlighted}</code></pre>\n"
        else:
            html += f"<pre><code>{content}</code></pre>\n"
        
        file.seek(0)
    
    html += """
        </div>
    </body>
    </html>
    """
    
    return html


def generate_pdf(files):
    """
    Genera un PDF del código (versión simplificada)
    Nota: Para producción se recomienda usar reportlab o weasyprint
    """
    try:
        from fpdf import FPDF
        
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Courier", size=10)
        
        pdf.cell(200, 10, txt="Código Python Convertido", ln=True, align='C')
        pdf.cell(200, 10, txt=datetime.now().strftime('%Y-%m-%d %H:%M:%S'), ln=True, align='C')
        pdf.ln(10)
        
        for file in files:
            content = file.read().decode('utf-8')
            
            pdf.set_font("Courier", 'B', size=12)
            pdf.cell(200, 10, txt=f"Archivo: {file.name}", ln=True)
            pdf.ln(5)
            
            pdf.set_font("Courier", size=8)
            for line in content.splitlines():
                pdf.multi_cell(0, 5, txt=line)
            
            pdf.ln(10)
            file.seek(0)
        
        return pdf.output(dest='S').encode('latin-1')
    
    except ImportError:
        return b"Error: La librería fpdf no está instalada. Por favor instálala con: pip install fpdf"


def generate_tree_structure(files):
    """
    Genera una estructura de árbol ASCII de los archivos
    """
    tree = []
    tree.append("📁 Proyecto Python")
    tree.append("│")
    
    for idx, file in enumerate(files):
        is_last = idx == len(files) - 1
        prefix = "└──" if is_last else "├──"
        tree.append(f"{prefix} 📄 {file.name}")
        
        if not is_last:
            tree.append("│")
    
    return "\n".join(tree)


def detect_todos(files):
    """
    Detecta TODOs, FIXMEs y notas en el código
    """
    todos = []
    patterns = {
        'TODO': r'#\s*TODO:?\s*(.+)',
        'FIXME': r'#\s*FIXME:?\s*(.+)',
        'NOTE': r'#\s*NOTE:?\s*(.+)',
        'HACK': r'#\s*HACK:?\s*(.+)',
        'XXX': r'#\s*XXX:?\s*(.+)'
    }
    
    for file in files:
        content = file.read().decode('utf-8')
        lines = content.splitlines()
        
        for line_num, line in enumerate(lines, 1):
            for tag, pattern in patterns.items():
                match = re.search(pattern, line, re.IGNORECASE)
                if match:
                    todos.append({
                        'file': file.name,
                        'line': line_num,
                        'type': tag,
                        'text': match.group(1).strip()
                    })
        
        file.seek(0)
    
    return todos


def analyze_complexity(files):
    """
    Analiza la complejidad ciclomática del código
    """
    complexity_data = {
        'total_complexity': 0,
        'average_complexity': 0,
        'high_complexity_functions': [],
        'functions_analyzed': 0
    }
    
    complexity_threshold = 10  # Umbral para alta complejidad
    
    for file in files:
        content = file.read().decode('utf-8')
        
        try:
            tree = ast.parse(content)
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    complexity = calculate_cyclomatic_complexity(node)
                    complexity_data['total_complexity'] += complexity
                    complexity_data['functions_analyzed'] += 1
                    
                    if complexity > complexity_threshold:
                        complexity_data['high_complexity_functions'].append({
                            'name': node.name,
                            'complexity': complexity,
                            'file': file.name
                        })
        
        except SyntaxError:
            pass
        
        file.seek(0)
    
    if complexity_data['functions_analyzed'] > 0:
        complexity_data['average_complexity'] = (
            complexity_data['total_complexity'] / complexity_data['functions_analyzed']
        )
    
    return complexity_data


def calculate_cyclomatic_complexity(node):
    """
    Calcula la complejidad ciclomática de una función
    """
    complexity = 1  # Complejidad base
    
    for child in ast.walk(node):
        # Incrementar por cada punto de decisión
        if isinstance(child, (ast.If, ast.For, ast.While, ast.ExceptHandler)):
            complexity += 1
        elif isinstance(child, ast.BoolOp):
            complexity += len(child.values) - 1
    
    return complexity


def check_pep8(files):
    """
    Verifica conformidad básica con PEP 8
    """
    issues = []
    
    for file in files:
        content = file.read().decode('utf-8')
        lines = content.splitlines()
        
        for line_num, line in enumerate(lines, 1):
            # Líneas muy largas (>79 caracteres)
            if len(line) > 79:
                issues.append({
                    'file': file.name,
                    'line': line_num,
                    'message': f'Línea demasiado larga ({len(line)} caracteres, máximo 79)'
                })
            
            # Espacios en blanco al final
            if line.rstrip() != line:
                issues.append({
                    'file': file.name,
                    'line': line_num,
                    'message': 'Espacios en blanco al final de la línea'
                })
            
            # Uso de tabs en lugar de espacios
            if '\t' in line:
                issues.append({
                    'file': file.name,
                    'line': line_num,
                    'message': 'Uso de tabulaciones en lugar de espacios'
                })
        
        file.seek(0)
    
    return issues


def detect_security_issues(files):
    """
    Detecta problemas de seguridad básicos
    """
    issues = []
    
    security_patterns = {
        'eval': (r'\beval\s*\(', 'HIGH', 'Uso de eval() puede ejecutar código arbitrario'),
        'exec': (r'\bexec\s*\(', 'HIGH', 'Uso de exec() puede ejecutar código arbitrario'),
        'pickle': (r'\bpickle\.loads?\s*\(', 'MEDIUM', 'pickle puede ejecutar código arbitrario'),
        'shell': (r'shell\s*=\s*True', 'HIGH', 'shell=True en subprocess es peligroso'),
        'password': (r'password\s*=\s*["\'].+["\']', 'HIGH', 'Password hardcoded en el código'),
        'api_key': (r'api[_-]?key\s*=\s*["\'].+["\']', 'HIGH', 'API key hardcoded en el código'),
        'secret': (r'secret\s*=\s*["\'].+["\']', 'MEDIUM', 'Secret hardcoded en el código'),
        'sql_injection': (r'execute\s*\(["\'].*%s.*["\']', 'HIGH', 'Posible vulnerabilidad de SQL injection'),
    }
    
    for file in files:
        content = file.read().decode('utf-8')
        
        for issue_type, (pattern, severity, description) in security_patterns.items():
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                line_num = content[:match.start()].count('\n') + 1
                issues.append({
                    'file': file.name,
                    'line': line_num,
                    'type': issue_type,
                    'severity': severity,
                    'description': description,
                    'code': match.group(0)
                })
        
        file.seek(0)
    
    return issues


def generate_dependency_graph(files):
    """
    Genera un mapa de dependencias (imports)
    """
    dependencies = {}
    
    for file in files:
        content = file.read().decode('utf-8')
        imports = []
        
        try:
            tree = ast.parse(content)
            
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.append(alias.name)
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        imports.append(node.module)
        
        except SyntaxError:
            pass
        
        dependencies[file.name] = list(set(imports))
        file.seek(0)
    
    return dependencies


def compare_files(file1, file2):
    """
    Compara dos archivos y muestra las diferencias
    """
    import difflib
    
    content1 = file1.read().decode('utf-8').splitlines()
    content2 = file2.read().decode('utf-8').splitlines()
    
    diff = difflib.unified_diff(
        content1,
        content2,
        fromfile=file1.name,
        tofile=file2.name,
        lineterm=''
    )
    
    return '\n'.join(diff)


def extract_functions_classes(files, element_name):
    """
    Extrae funciones o clases específicas por nombre
    """
    result = []
    
    for file in files:
        content = file.read().decode('utf-8')
        
        try:
            tree = ast.parse(content)
            
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                    if node.name == element_name or element_name in node.name:
                        # Extraer el código de la función/clase
                        lines = content.splitlines()
                        if hasattr(node, 'end_lineno'):
                            code = '\n'.join(lines[node.lineno-1:node.end_lineno])
                            result.append(f"# De {file.name}:\n{code}\n")
        
        except SyntaxError:
            pass
        
        file.seek(0)
    
    return '\n'.join(result) if result else f"No se encontró '{element_name}'"


def minify_code(files, remove_comments=True, remove_docstrings=False, remove_blank_lines=True):
    """
    Minifica el código eliminando elementos innecesarios
    """
    result = []
    
    for file in files:
        content = file.read().decode('utf-8')
        lines = content.splitlines()
        
        minified_lines = []
        in_multiline_string = False
        quote_char = None
        
        for line in lines:
            stripped = line.strip()
            
            # Eliminar líneas en blanco
            if remove_blank_lines and not stripped:
                continue
            
            # Eliminar comentarios
            if remove_comments and stripped.startswith('#'):
                continue
            
            # Detectar docstrings multilinea
            if '"""' in line or "'''" in line:
                if not in_multiline_string:
                    in_multiline_string = True
                    quote_char = '"""' if '"""' in line else "'''"
                elif quote_char in line:
                    in_multiline_string = False
                    if remove_docstrings:
                        continue
            
            if remove_docstrings and in_multiline_string:
                continue
            
            minified_lines.append(line)
        
        result.append(f"# {file.name}\n")
        result.extend(minified_lines)
        result.append("\n")
        
        file.seek(0)
    
    return '\n'.join(result)


def obfuscate_sensitive_data(files):
    """
    Ofusca datos sensibles como passwords, API keys, etc.
    """
    sensitive_patterns = {
        r'password\s*=\s*["\']([^"\']+)["\']': 'password = "***REDACTED***"',
        r'api[_-]?key\s*=\s*["\']([^"\']+)["\']': 'api_key = "***REDACTED***"',
        r'secret\s*=\s*["\']([^"\']+)["\']': 'secret = "***REDACTED***"',
        r'token\s*=\s*["\']([^"\']+)["\']': 'token = "***REDACTED***"',
        r'aws[_-]?secret\s*=\s*["\']([^"\']+)["\']': 'aws_secret = "***REDACTED***"',
    }
    
    result = []
    
    for file in files:
        content = file.read().decode('utf-8')
        
        obfuscated_content = content
        
        for pattern, replacement in sensitive_patterns.items():
            obfuscated_content = re.sub(pattern, replacement, obfuscated_content, flags=re.IGNORECASE)
        
        result.append(f"# {file.name}\n")
        result.append(obfuscated_content)
        result.append("\n")
        
        file.seek(0)
    
    return '\n'.join(result)
