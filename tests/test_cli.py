from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_532a8c():
    raw = [" nord ", "beacon\n", "  ", "alpha"]
    assert process_data(raw) == ["nord", "beacon", "alpha"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
