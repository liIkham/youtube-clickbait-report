from services.csv_reader import read_csv_files


def test_read_csv_files_reads_all_files(tmp_path):
    first_file = tmp_path / "stats1.csv"
    second_file = tmp_path / "stats2.csv"

    first_file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "Video A,10.5,50,1000,100,3.5\n",
        encoding="utf-8",
    )

    second_file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "Video B,20.0,30,2000,200,4.0\n",
        encoding="utf-8",
    )

    videos = read_csv_files([first_file, second_file])

    assert len(videos) == 2

    assert videos[0].title == "Video A"
    assert videos[0].ctr == 10.5
    assert videos[0].retention_rate == 50.0

    assert videos[1].title == "Video B"
    assert videos[1].ctr == 20.0
    assert videos[1].retention_rate == 30.0