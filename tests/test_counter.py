from wordcounter.main import count_words, main


def test_count_words_basic():
    assert count_words("Hi hi, there!") == {"hi": 2, "there": 1}


def test_count_words_empty():
    assert count_words("") == {}


def test_main_ok(tmp_path, capsys):
    f = tmp_path / "a.txt"
    f.write_text("a b a", encoding="utf-8")
    assert main([str(f), "-n", "1"]) == 0
    out = capsys.readouterr().out
    assert "Total words: 3" in out
    assert "a: 2" in out


def test_main_missing_file(capsys):
    assert main(["nope.txt"]) == 1
    assert "Error" in capsys.readouterr().err