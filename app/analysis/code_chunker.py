
from app.analysis.ast_parser import parse_python_code


def get_node_text(node, source_bytes):
    return source_bytes[
        node.start_byte:node.end_byte
    ].decode("utf-8", errors="replace")


def get_node_name(node, source_bytes):

    name_node = node.child_by_field_name("name")

    if name_node:
        return get_node_text(name_node, source_bytes)

    return "unknown"


def extract_function_calls(node, source_bytes):

    calls = set()

    def traverse(current_node):

        if current_node.type == "call":

            function_node = current_node.child_by_field_name(
                "function"
            )

            if function_node:
                call_name = get_node_text(
                    function_node, source_bytes
                )

                calls.add(call_name)

        for child in current_node.children:
            traverse(child)

    traverse(node)

    return sorted(calls)


def extract_code_structure(source_code, file_path):

    tree, source_bytes = parse_python_code(source_code)

    root = tree.root_node

    functions = []
    classes = []
    imports = []

    def traverse(node, parent_class=None):

        current_class = parent_class

        # Identify classes
        if node.type == "class_definition":

            class_name = get_node_name(
                node, source_bytes
            )

            classes.append({
                "name": class_name,
                "file_path": file_path,
                "start_line": node.start_point.row + 1,
                "end_line": node.end_point.row + 1,
                "source": get_node_text(node, source_bytes)
            })

            current_class = class_name

        # Identify functions and methods
        if node.type == "function_definition":

            function_name = get_node_name(
                node, source_bytes
            )

            functions.append({
                "name": function_name,
                "type": (
                    "method" if current_class else "function"
                ),
                "parent_class": current_class,
                "file_path": file_path,
                "start_line": node.start_point.row + 1,
                "end_line": node.end_point.row + 1,
                "calls": extract_function_calls(
                    node, source_bytes
                ),
                "source": get_node_text(node, source_bytes)
            })

        # Identify imports
        if node.type in (
            "import_statement",
            "import_from_statement"
        ):

            imports.append({
                "statement": get_node_text(
                    node, source_bytes
                ),
                "line": node.start_point.row + 1
            })

        # Continue traversing child nodes
        for child in node.children:
            traverse(child, current_class)

    traverse(root)

    return {
        "file_path": file_path,
        "has_syntax_errors": root.has_error,
        "classes": classes,
        "functions": functions,
        "imports": imports
    }


def build_repository_structure(extracted_data):

    repository_structure = []

    total_classes = 0
    total_functions = 0
    total_methods = 0

    for file_data in extracted_data:

        # Currently processing Python files only
        if file_data["extension"] != ".py":
            continue

        print(
            f"Analyzing: {file_data['file_path']}"
        )

        structure = extract_code_structure(
            file_data["content"],
            file_data["file_path"]
        )

        total_classes += len(structure["classes"])

        total_functions += sum(
            1 for function in structure["functions"]
            if function["type"] == "function"
        )

        total_methods += sum(
            1 for function in structure["functions"]
            if function["type"] == "method"
        )

        repository_structure.append(structure)

    summary = {
        "total_python_files": len(repository_structure),
        "total_classes": total_classes,
        "total_functions": total_functions,
        "total_methods": total_methods
    }

    return {
        "summary": summary,
        "files": repository_structure
    }
