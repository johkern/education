"""
Flask web application for the notebook environment.
"""
from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import uuid
from notebook_engine import Notebook

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'

# Store active notebooks in memory (in production, use a database)
notebooks = {}

# Default notebook on startup
default_notebook = Notebook("Welcome Notebook")
default_notebook.add_cell("cell-1", "# Welcome to Python Notebook!\nprint('Hello, World!')")
default_notebook.add_cell("cell-2", "# Try some calculations\nx = 10\ny = 20\nprint(f'{x} + {y} = {x + y}')")
notebooks['default'] = default_notebook


@app.route('/')
def index():
    """Render the main notebook interface."""
    return render_template('notebook.html')


@app.route('/api/notebook/<notebook_id>', methods=['GET'])
def get_notebook(notebook_id):
    """Get notebook data."""
    if notebook_id not in notebooks:
        return jsonify({'error': 'Notebook not found'}), 404
    
    notebook = notebooks[notebook_id]
    return jsonify(notebook.to_dict())


@app.route('/api/notebook/<notebook_id>/cell', methods=['POST'])
def add_cell(notebook_id):
    """Add a new cell to the notebook."""
    if notebook_id not in notebooks:
        return jsonify({'error': 'Notebook not found'}), 404
    
    data = request.json
    cell_id = data.get('cell_id', str(uuid.uuid4()))
    code = data.get('code', '')
    
    notebook = notebooks[notebook_id]
    cell = notebook.add_cell(cell_id, code)
    
    return jsonify(cell.to_dict())


@app.route('/api/notebook/<notebook_id>/cell/<cell_id>', methods=['PUT'])
def update_cell(notebook_id, cell_id):
    """Update cell code."""
    if notebook_id not in notebooks:
        return jsonify({'error': 'Notebook not found'}), 404
    
    notebook = notebooks[notebook_id]
    cell = notebook.get_cell(cell_id)
    
    if not cell:
        return jsonify({'error': 'Cell not found'}), 404
    
    data = request.json
    cell.code = data.get('code', cell.code)
    
    return jsonify(cell.to_dict())


@app.route('/api/notebook/<notebook_id>/cell/<cell_id>', methods=['DELETE'])
def delete_cell(notebook_id, cell_id):
    """Delete a cell."""
    if notebook_id not in notebooks:
        return jsonify({'error': 'Notebook not found'}), 404
    
    notebook = notebooks[notebook_id]
    success = notebook.remove_cell(cell_id)
    
    if success:
        return jsonify({'success': True})
    else:
        return jsonify({'error': 'Cell not found'}), 404


@app.route('/api/notebook/<notebook_id>/execute/<cell_id>', methods=['POST'])
def execute_cell(notebook_id, cell_id):
    """Execute a specific cell."""
    if notebook_id not in notebooks:
        return jsonify({'error': 'Notebook not found'}), 404
    
    notebook = notebooks[notebook_id]
    result = notebook.execute_cell(cell_id)
    
    return jsonify(result)


@app.route('/api/notebook/<notebook_id>/execute-all', methods=['POST'])
def execute_all(notebook_id):
    """Execute all cells in the notebook."""
    if notebook_id not in notebooks:
        return jsonify({'error': 'Notebook not found'}), 404
    
    notebook = notebooks[notebook_id]
    results = notebook.execute_all()
    
    return jsonify({'results': results})


@app.route('/api/notebook/<notebook_id>/clear', methods=['POST'])
def clear_outputs(notebook_id):
    """Clear all outputs."""
    if notebook_id not in notebooks:
        return jsonify({'error': 'Notebook not found'}), 404
    
    notebook = notebooks[notebook_id]
    notebook.clear_outputs()
    
    return jsonify({'success': True})


@app.route('/api/notebook/<notebook_id>/reset', methods=['POST'])
def reset_namespace(notebook_id):
    """Reset the notebook namespace."""
    if notebook_id not in notebooks:
        return jsonify({'error': 'Notebook not found'}), 404
    
    notebook = notebooks[notebook_id]
    notebook.reset_namespace()
    notebook.clear_outputs()
    
    return jsonify({'success': True})


@app.route('/api/notebook/new', methods=['POST'])
def new_notebook():
    """Create a new notebook."""
    data = request.json or {}
    name = data.get('name', 'Untitled Notebook')
    notebook_id = str(uuid.uuid4())
    
    notebook = Notebook(name)
    notebook.add_cell(str(uuid.uuid4()), "# New Cell\nprint('Hello!')")
    notebooks[notebook_id] = notebook
    
    return jsonify({
        'notebook_id': notebook_id,
        'notebook': notebook.to_dict()
    })


if __name__ == '__main__':
    import os
    # Only enable debug mode if explicitly set via environment variable
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode, host='0.0.0.0', port=5000)
