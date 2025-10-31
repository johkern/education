"""
Simple tests for the notebook engine.
Run with: python test_notebook.py
"""
from notebook_engine import Notebook, Cell


def test_cell_creation():
    """Test creating cells."""
    cell = Cell("test-1", "print('test')")
    assert cell.cell_id == "test-1"
    assert cell.code == "print('test')"
    assert cell.executed == False
    print("✓ Cell creation test passed")


def test_notebook_creation():
    """Test creating a notebook."""
    nb = Notebook("Test Notebook")
    assert nb.name == "Test Notebook"
    assert len(nb.cells) == 0
    print("✓ Notebook creation test passed")


def test_add_cell():
    """Test adding cells to a notebook."""
    nb = Notebook("Test")
    cell = nb.add_cell("cell-1", "x = 10")
    assert len(nb.cells) == 1
    assert nb.cells[0].cell_id == "cell-1"
    print("✓ Add cell test passed")


def test_execute_cell():
    """Test executing a cell."""
    nb = Notebook("Test")
    nb.add_cell("cell-1", "print('Hello')")
    result = nb.execute_cell("cell-1")
    
    assert result['success'] == True
    assert 'Hello' in result['output']
    print("✓ Execute cell test passed")


def test_execute_with_state():
    """Test that state persists across cells."""
    nb = Notebook("Test")
    nb.add_cell("cell-1", "x = 10")
    nb.add_cell("cell-2", "y = x + 5\nprint(y)")
    
    nb.execute_cell("cell-1")
    result = nb.execute_cell("cell-2")
    
    assert result['success'] == True
    assert '15' in result['output']
    print("✓ State persistence test passed")


def test_error_handling():
    """Test error handling."""
    nb = Notebook("Test")
    nb.add_cell("cell-1", "print(undefined_variable)")
    result = nb.execute_cell("cell-1")
    
    assert result['success'] == False
    assert 'NameError' in result['error']
    print("✓ Error handling test passed")


def test_save_load():
    """Test saving and loading notebooks."""
    import os
    import tempfile
    
    # Create and save notebook
    nb1 = Notebook("Test Notebook")
    nb1.add_cell("cell-1", "print('test')")
    
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        filepath = f.name
    
    try:
        nb1.save(filepath)
        
        # Load notebook
        nb2 = Notebook.load(filepath)
        
        assert nb2.name == "Test Notebook"
        assert len(nb2.cells) == 1
        assert nb2.cells[0].code == "print('test')"
        print("✓ Save/Load test passed")
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)


def test_clear_outputs():
    """Test clearing outputs."""
    nb = Notebook("Test")
    nb.add_cell("cell-1", "print('test')")
    nb.execute_cell("cell-1")
    
    assert nb.cells[0].output != ""
    
    nb.clear_outputs()
    
    assert nb.cells[0].output == ""
    assert nb.cells[0].executed == False
    print("✓ Clear outputs test passed")


def test_reset_namespace():
    """Test resetting namespace."""
    nb = Notebook("Test")
    nb.add_cell("cell-1", "x = 10")
    nb.add_cell("cell-2", "print(x)")
    
    nb.execute_cell("cell-1")
    result1 = nb.execute_cell("cell-2")
    assert result1['success'] == True
    
    # Reset namespace
    nb.reset_namespace()
    
    # Now x should be undefined
    result2 = nb.execute_cell("cell-2")
    assert result2['success'] == False
    print("✓ Reset namespace test passed")


if __name__ == "__main__":
    print("Running notebook engine tests...\n")
    
    test_cell_creation()
    test_notebook_creation()
    test_add_cell()
    test_execute_cell()
    test_execute_with_state()
    test_error_handling()
    test_save_load()
    test_clear_outputs()
    test_reset_namespace()
    
    print("\n✅ All tests passed!")
