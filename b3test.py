from b3 import determine_winner

def test_team_a_wins():
    match = {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    }
    assert determine_winner(match) == "T1"


def test_match_draw():
    match = {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 1,
        "score_b": 1,
        "status": "Completed"
    }
    assert determine_winner(match) == "Draw"


def test_match_pending():
    match = {
        "match_id": "M03",
        "team_a": "G2",
        "team_b": "FNC",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    assert determine_winner(match) == "Not Started"


print("Đang chạy hệ thống Unit Test...")
try:
    test_team_a_wins()
    test_match_draw()
    test_match_pending()
    print("Chúc mừng! Tất cả các Test Cases đã vượt qua (PASSED) thành công.")
except AssertionError:
    print("Cảnh báo: Có lỗi logic xảy ra trong hàm test.")