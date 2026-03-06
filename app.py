
import ast
import gradio as gr

def analyze_code(code):
    try:
        tree = ast.parse(code)
        functions = []

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                func_name = node.name
                params = [arg.arg for arg in node.args.args]

                returns = []
                for n in ast.walk(node):
                    if isinstance(n, ast.Return):
                        returns.append(ast.unparse(n.value) if n.value else "None")

                functions.append({
                    "name": func_name,
                    "params": params,
                    "returns": returns
                })

        return functions
    except Exception as e:
        return f"Error: {str(e)}"

def generate_docstring(code, style):
    analysis = analyze_code(code)

    if isinstance(analysis, str):
        return analysis

    if not analysis:
        return "No functions found in the code."

    output = ""

    for func in analysis:
        name = func["name"]
        params = func["params"]
        returns = func["returns"]

        if style == "Google":
            doc = f'"""\n{name} function.\n\n'
            if params:
                doc += "Args:\n"
                for p in params:
                    doc += f"    {p} (type): Description of {p}.\n"
                doc += "\n"

            if returns:
                doc += "Returns:\n"
                doc += f"    type: {returns[0]}\n"

            doc += '"""\n'

        else:
            doc = f'"""\n{name} function.\n\n'
            if params:
                doc += "Parameters\n----------\n"
                for p in params:
                    doc += f"{p} : type\n    Description of {p}\n"
                doc += "\n"

            if returns:
                doc += "Returns\n-------\n"
                doc += "type\n    Description of return value\n"

            doc += '"""\n'

        output += f"\nFunction: {name}\n{doc}\n"

    return output

interface = gr.Interface(
    fn=generate_docstring,
    inputs=[
        gr.Textbox(lines=15, label="Paste Python Code Here"),
        gr.Radio(["Google", "NumPy"], label="Select Docstring Style")
    ],
    outputs=gr.Textbox(lines=20, label="Generated Docstring"),
    title="Doc-Genie 🧞 Intelligent Docstring Generator",
    description="Automatically generate context-aware Python docstrings using AST analysis."
)

if __name__ == "__main__":
    interface.launch()
