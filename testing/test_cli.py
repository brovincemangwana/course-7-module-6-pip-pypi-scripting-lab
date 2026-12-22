from main import main


def test_add_then_complete_task(tmp_path, capsys):
    db = str(tmp_path / "tasks.json")
    assert main(["--file", db, "add-task", "amina", "Write report"]) == 0
    assert main(["--file", db, "complete-task", "amina", "Write report"]) == 0
    out = capsys.readouterr().out
    assert "Added" in out and "Completed" in out


def test_complete_unknown_task_fails(tmp_path, capsys):
    db = str(tmp_path / "tasks.json")
    assert main(["--file", db, "complete-task", "amina", "Nope"]) == 1
    assert "not found" in capsys.readouterr().out


def test_duplicate_task_rejected(tmp_path):
    db = str(tmp_path / "tasks.json")
    main(["--file", db, "add-task", "amina", "A"])
    assert main(["--file", db, "add-task", "amina", "A"]) == 1
