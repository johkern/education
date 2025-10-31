# Python Notebook Environment

A lightweight, web-based Python notebook environment for interactive coding and learning.

## Features

- **Interactive Code Cells**: Write and execute Python code in separate cells
- **Live Output**: See execution results and errors in real-time
- **Persistent State**: Variables and functions persist across cells in the same session
- **Cell Management**: Add, delete, and organize cells as needed
- **Error Handling**: Clear error messages with stack traces
- **Multiple Operations**:
  - Run individual cells
  - Run all cells in sequence
  - Clear all outputs
  - Reset namespace to start fresh

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Starting the Notebook Server

```bash
python app.py
```

The server will start on `http://localhost:5000`

**For development with debug mode enabled:**
```bash
FLASK_DEBUG=true python app.py
```

### Using the Notebook

1. **Write Code**: Type Python code in any cell
2. **Run Cell**: Click the "▶ Run" button on a cell to execute it
3. **Run All**: Click "▶ Run All" in the toolbar to execute all cells in order
4. **Add Cell**: Click the "+ Add Cell" button to create a new cell
5. **Delete Cell**: Click "Delete" on any cell to remove it
6. **Clear Outputs**: Remove all output displays while keeping the code
7. **Reset Namespace**: Clear all variables and start with a fresh Python environment

### Example Notebooks

Check the `examples/` directory for sample notebooks:
- `python_basics.json`: Tutorial covering Python fundamentals

To load an example notebook programmatically, use the notebook engine:

```python
from notebook_engine import Notebook

# Load a notebook
nb = Notebook.load('examples/python_basics.json')

# Execute all cells
results = nb.execute_all()

# Save modified notebook
nb.save('my_notebook.json')
```

## Architecture

### Components

1. **notebook_engine.py**: Core engine for managing cells and executing code
   - `Cell`: Represents a single code cell
   - `Notebook`: Manages multiple cells and execution state

2. **app.py**: Flask web application providing the REST API
   - Endpoints for cell CRUD operations
   - Execution endpoints
   - Notebook management

3. **templates/notebook.html**: Web-based user interface
   - Responsive design
   - Real-time code execution
   - Interactive cell management

### API Endpoints

- `GET /api/notebook/<notebook_id>`: Get notebook data
- `POST /api/notebook/<notebook_id>/cell`: Add a new cell
- `PUT /api/notebook/<notebook_id>/cell/<cell_id>`: Update cell code
- `DELETE /api/notebook/<notebook_id>/cell/<cell_id>`: Delete a cell
- `POST /api/notebook/<notebook_id>/execute/<cell_id>`: Execute a cell
- `POST /api/notebook/<notebook_id>/execute-all`: Execute all cells
- `POST /api/notebook/<notebook_id>/clear`: Clear all outputs
- `POST /api/notebook/<notebook_id>/reset`: Reset namespace
- `POST /api/notebook/new`: Create a new notebook

## File Format

Notebooks are saved as JSON files with the following structure:

```json
{
  "name": "Notebook Name",
  "cells": [
    {
      "cell_id": "unique-id",
      "code": "print('Hello, World!')",
      "output": "",
      "error": "",
      "executed": false
    }
  ]
}
```

## Development

### Running in Development Mode

The application runs in debug mode by default when started with `python app.py`.

### Testing

You can test the notebook engine directly:

```python
from notebook_engine import Notebook, Cell

# Create a new notebook
nb = Notebook("Test Notebook")

# Add cells
nb.add_cell("cell-1", "x = 10\nprint(x)")
nb.add_cell("cell-2", "y = 20\nprint(x + y)")

# Execute cells
result = nb.execute_cell("cell-1")
print(result)

# Execute all
results = nb.execute_all()
```

## Security Notes

⚠️ **Important**: This notebook environment executes arbitrary Python code. It should only be used in trusted environments or sandboxed containers. Do not expose this to the public internet without proper security measures.

## Future Enhancements

Potential improvements:
- Markdown cells for documentation
- Code syntax highlighting
- Auto-completion
- Cell execution order tracking
- Export to various formats (HTML, PDF, .ipynb)
- Multi-user support with authentication
- Persistent storage with database
- File upload/download capabilities
- Plotting and visualization support

## License

This is an educational project. Feel free to use and modify as needed.
