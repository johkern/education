"""
Core notebook engine for executing Python code cells.
"""
import sys
import io
import traceback
from contextlib import redirect_stdout, redirect_stderr
import json
from typing import Dict, List, Any


class Cell:
    """Represents a single code cell in a notebook."""
    
    def __init__(self, cell_id: str, code: str = ""):
        self.cell_id = cell_id
        self.code = code
        self.output = ""
        self.error = ""
        self.executed = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert cell to dictionary."""
        return {
            'cell_id': self.cell_id,
            'code': self.code,
            'output': self.output,
            'error': self.error,
            'executed': self.executed
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Cell':
        """Create cell from dictionary."""
        cell = cls(data['cell_id'], data.get('code', ''))
        cell.output = data.get('output', '')
        cell.error = data.get('error', '')
        cell.executed = data.get('executed', False)
        return cell


class Notebook:
    """Represents a notebook with multiple cells."""
    
    def __init__(self, name: str = "Untitled"):
        self.name = name
        self.cells: List[Cell] = []
        self.global_namespace = {}
    
    def add_cell(self, cell_id: str, code: str = "") -> Cell:
        """Add a new cell to the notebook."""
        cell = Cell(cell_id, code)
        self.cells.append(cell)
        return cell
    
    def get_cell(self, cell_id: str) -> Cell:
        """Get a cell by ID."""
        for cell in self.cells:
            if cell.cell_id == cell_id:
                return cell
        return None
    
    def remove_cell(self, cell_id: str) -> bool:
        """Remove a cell from the notebook."""
        for i, cell in enumerate(self.cells):
            if cell.cell_id == cell_id:
                self.cells.pop(i)
                return True
        return False
    
    def execute_cell(self, cell_id: str) -> Dict[str, Any]:
        """Execute a specific cell and return results."""
        cell = self.get_cell(cell_id)
        if not cell:
            return {'error': 'Cell not found'}
        
        # Capture stdout and stderr
        stdout_capture = io.StringIO()
        stderr_capture = io.StringIO()
        
        try:
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                # Execute the code in the global namespace
                exec(cell.code, self.global_namespace)
            
            cell.output = stdout_capture.getvalue()
            cell.error = stderr_capture.getvalue()
            cell.executed = True
            
            return {
                'success': True,
                'output': cell.output,
                'error': cell.error
            }
        except Exception as e:
            error_msg = traceback.format_exc()
            cell.error = error_msg
            cell.output = stdout_capture.getvalue()
            cell.executed = True
            
            return {
                'success': False,
                'output': cell.output,
                'error': error_msg
            }
    
    def execute_all(self) -> List[Dict[str, Any]]:
        """Execute all cells in order."""
        results = []
        for cell in self.cells:
            result = self.execute_cell(cell.cell_id)
            results.append(result)
        return results
    
    def clear_outputs(self):
        """Clear all cell outputs."""
        for cell in self.cells:
            cell.output = ""
            cell.error = ""
            cell.executed = False
    
    def reset_namespace(self):
        """Reset the global namespace."""
        self.global_namespace = {}
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert notebook to dictionary."""
        return {
            'name': self.name,
            'cells': [cell.to_dict() for cell in self.cells]
        }
    
    def save(self, filepath: str):
        """Save notebook to a JSON file."""
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)
    
    @classmethod
    def load(cls, filepath: str) -> 'Notebook':
        """Load notebook from a JSON file."""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        notebook = cls(data.get('name', 'Untitled'))
        for cell_data in data.get('cells', []):
            cell = Cell.from_dict(cell_data)
            notebook.cells.append(cell)
        
        return notebook
