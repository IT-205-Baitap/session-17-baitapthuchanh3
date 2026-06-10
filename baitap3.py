import itertools


teams_list = []
match_schedule = []

def display_menu():
    """
    Hiển thị menu hệ thống.
    """

    print("\n============= ESPORTS MATCHMAKER =============")
    print("1. Nhập danh sách Đội tuyển")
    print("2. Tạo lịch thi đấu (Combinations)")
    print("3. Tạo mã trận đấu tự động")
    print("4. Đóng hệ thống")
    print("==============================================")


def input_teams():
    """
    Nhập danh sách đội tuyển.
    """

    global teams_list

    print("\n--- NHẬP DANH SÁCH ---")

    raw_input_teams = input(
        "Nhập các đội (cách nhau bởi dấu phẩy): "
    )

    temp_list = [
        team.strip().upper()
        for team in raw_input_teams.split(",")
        if team.strip()
    ]

    unique_teams = []

    for team in temp_list:
        if team not in unique_teams:
            unique_teams.append(team)

    teams_list = unique_teams

    print(
        f"Đã ghi nhận {len(teams_list)} đội: "
        f"{teams_list}"
    )


def create_match_schedule():
    """
    Sinh lịch thi đấu vòng tròn một lượt.
    """

    global match_schedule

    if len(teams_list) < 2:
        print(
            "Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu."
        )
        return

    matches = itertools.combinations(
        teams_list,
        2
    )

    match_schedule = [
        f"{team_a} vs {team_b}"
        for team_a, team_b in matches
    ]

    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")

    for index, match in enumerate(
        match_schedule,
        start=1
    ):
        print(f"{index}. {match}")

    print(
        f"Tổng số trận đấu: "
        f"{len(match_schedule)} trận."
    )


def generate_match_ids():
    """
    Sinh mã Match ID.
    """

    if not match_schedule:
        print(
            "Vui lòng tạo lịch thi đấu trước khi sinh mã ID."
        )
        return

    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")

    for index, match in enumerate(
        match_schedule,
        start=1
    ):

        team_a, team_b = match.split(" vs ")

        code_a = f"{team_a[:3]:X<3}"
        code_b = f"{team_b[:3]:X<3}"

        match_id = (
            f"M{index:02d}-{code_a}-{code_b}"
        )

        print(
            f"Trận {index} ({match}) "
            f"-> ID: {match_id}"
        )


def main():
    """
    Chương trình chính.
    """

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-4): "
        ).strip()

        if choice == "1":

            input_teams()

        elif choice == "2":

            create_match_schedule()

        elif choice == "3":

            generate_match_ids()

        elif choice == "4":

            print(
                "\nĐóng hệ thống Esports Matchmaker..."
            )
            print("Tạm biệt!")
            break

        else:

            print(
                "Lựa chọn không hợp lệ!"
            )


main()