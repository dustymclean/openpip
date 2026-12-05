from core.safety import assert_public_safe_columns

def test_private_columns_detected():
    ok, private = assert_public_safe_columns(["brand", "product_name", "supplier_cost", "retail_price"])
    assert not ok
    assert "supplier_cost" in private

def test_public_columns_allowed():
    ok, private = assert_public_safe_columns(["brand", "product_name", "retail_price"])
    assert ok
    assert private == []
