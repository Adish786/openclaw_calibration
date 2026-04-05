from src.legal.obligations import partition_obligations

def test_partition():
    res = partition_obligations()
    assert "personal_obligations" in res
    assert len(res["personal_obligations"]) > 0