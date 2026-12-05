import pytest
from core.paths import within_directory
from core.config import load_config
from core.connectors import run_connector_action, ConnectorError
from tools.table_tools import compare_tables

def test_inbox_boundary(tmp_path):
    with pytest.raises(ValueError):
        within_directory(tmp_path, '../outside.txt')
    with pytest.raises(ValueError):
        within_directory(tmp_path, '/etc/passwd')
    assert within_directory(tmp_path, 'sample.csv') == tmp_path / 'sample.csv'

def test_disabled_connector():
    with pytest.raises(ConnectorError):
        run_connector_action(load_config(),'github','unknown')

def test_synthetic_table_diff(tmp_path):
    config = load_config()
    config['paths']['reports_dir'] = str(tmp_path)
    result = compare_tables(config,'example_old.csv','example_new.csv','sku')
    assert 'Added rows: 1' in result
    assert 'Removed rows: 1' in result
    assert 'Shared rows: 1' in result
    assert len(list(tmp_path.glob('*.csv'))) == 3
