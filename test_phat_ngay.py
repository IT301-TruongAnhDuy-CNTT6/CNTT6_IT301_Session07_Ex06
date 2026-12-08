from phat_ngay import Playlist, play_now


def make_playlist():
    playlist = Playlist()
    for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
        playlist.add_last(code)
    return playlist


def test_move_middle_to_head():
    playlist = make_playlist()
    assert play_now(playlist, "ZM003") is True
    assert playlist.to_text() == "ZM003 -> ZM001 -> ZM002 -> ZM004 -> None"
    assert playlist.size == 4


def test_move_tail_and_update_tail():
    playlist = make_playlist()
    assert play_now(playlist, "ZM004") is True
    assert playlist.to_text() == "ZM004 -> ZM001 -> ZM002 -> ZM003 -> None"
    assert playlist.tail.value == "ZM003"
    playlist.add_last("ZM005")
    assert playlist.to_text() == "ZM004 -> ZM001 -> ZM002 -> ZM003 -> ZM005 -> None"


def test_play_head_again():
    playlist = make_playlist()
    assert play_now(playlist, "ZM001") is True
    assert playlist.to_text() == "ZM001 -> ZM002 -> ZM003 -> ZM004 -> None"
    assert playlist.size == 4


def test_missing_song_does_not_change_playlist():
    playlist = make_playlist()
    before = playlist.to_text()
    assert play_now(playlist, "ZM999") is False
    assert playlist.to_text() == before
    assert playlist.size == 4


def test_empty_playlist():
    playlist = Playlist()
    assert play_now(playlist, "ZM001") is False
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.size == 0
