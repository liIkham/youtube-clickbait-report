from main import main


def test_cli_prints_clickbait_report_from_multiple_files(tmp_path, capsys):
    first_file = tmp_path / "stats1.csv"
    second_file = tmp_path / "stats2.csv"

    first_file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "Video A,18.0,35.0,1000,100,3.5\n"
        "Video B,25.0,20.0,2000,200,4.0\n",
        encoding="utf-8",
    )

    second_file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "Video C,10.0,30.0,3000,300,5.0\n"
        "Video D,16.0,45.0,4000,400,6.0\n",
        encoding="utf-8",
    )

    exit_code = main(
        [
            "--files",
            str(first_file),
            str(second_file),
            "--report",
            "clickbait",
        ]
    )

    captured = capsys.readouterr()

    assert exit_code == 0

    assert "Video B" in captured.out
    assert "Video A" in captured.out

    assert "Video C" not in captured.out
    assert "Video D" not in captured.out

    assert captured.out.index("Video B") < captured.out.index("Video A")


def test_cli_returns_error_for_unknown_report(tmp_path, capsys):
    file_path = tmp_path / "stats.csv"

    file_path.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "Video A,18.0,35.0,1000,100,3.5\n",
        encoding="utf-8",
    )

    exit_code = main(
        [
            "--files",
            str(file_path),
            "--report",
            "unknown",
        ]
    )

    captured = capsys.readouterr()

    assert exit_code == 1
    assert "unknown report" in captured.err


def test_cli_returns_error_for_missing_file(tmp_path, capsys):
    missing_file = tmp_path / "missing.csv"

    exit_code = main(
        [
            "--files",
            str(missing_file),
            "--report",
            "clickbait",
        ]
    )

    captured = capsys.readouterr()

    assert exit_code == 1
    assert "file not found" in captured.err