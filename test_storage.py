from storage import init_db, save_result, get_results


def test_saved_result_can_be_read_back(tmp_path):
    db = tmp_path / "test.db"
    init_db(db)
    save_result("8.8.8.8", True, 14.2, path=db)

    rows = get_results(db)

    assert len(rows) == 1
    assert rows[0][1] == "8.8.8.8"
    assert rows [0][3] == 14.2

def test_down_host_stores_no_time(tmp_path):
    db = tmp_path / "test.db"
    init_db(db)
    save_result("10.255.255.1", False, None, path=db)

    rows = get_results(db)

    assert len(rows) == 1
    assert rows[0][2] == 0
    assert rows[0][3] is None