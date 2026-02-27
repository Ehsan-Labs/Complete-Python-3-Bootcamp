"""بازی دوز (Tic-Tac-Toe) در ترمینال.

اجرا:
    python dooz.py
"""

from __future__ import annotations


def print_board(board: list[str]) -> None:
    """صفحه بازی را چاپ می‌کند.

    اندیس ۰ استفاده نمی‌شود تا شماره خانه‌ها برای کاربر ۱ تا ۹ باشد.
    """
    print("\n" + "-" * 13)
    print(f" {board[7]} | {board[8]} | {board[9]}")
    print("---+---+---")
    print(f" {board[4]} | {board[5]} | {board[6]}")
    print("---+---+---")
    print(f" {board[1]} | {board[2]} | {board[3]}")
    print("-" * 13)


def place_marker(board: list[str], marker: str, position: int) -> None:
    board[position] = marker


def win_check(board: list[str], mark: str) -> bool:
    return (
        (board[7] == board[8] == board[9] == mark)
        or (board[4] == board[5] == board[6] == mark)
        or (board[1] == board[2] == board[3] == mark)
        or (board[7] == board[4] == board[1] == mark)
        or (board[8] == board[5] == board[2] == mark)
        or (board[9] == board[6] == board[3] == mark)
        or (board[7] == board[5] == board[3] == mark)
        or (board[9] == board[5] == board[1] == mark)
    )


def space_check(board: list[str], position: int) -> bool:
    return board[position] == " "


def full_board_check(board: list[str]) -> bool:
    return all(space != " " for space in board[1:])


def player_choice(board: list[str], player_name: str) -> int:
    while True:
        choice = input(f"{player_name}، شماره خانه (1 تا 9) را انتخاب کن: ").strip()
        if not choice.isdigit():
            print("ورودی نامعتبر است. لطفاً فقط عدد وارد کن.")
            continue

        position = int(choice)
        if position < 1 or position > 9:
            print("عدد باید بین 1 تا 9 باشد.")
            continue

        if not space_check(board, position):
            print("این خانه قبلاً پر شده است. یک خانه دیگر انتخاب کن.")
            continue

        return position


def choose_markers() -> tuple[str, str]:
    while True:
        marker = input("بازیکن 1: X یا O را انتخاب کن: ").strip().upper()
        if marker in {"X", "O"}:
            return ("X", "O") if marker == "X" else ("O", "X")
        print("فقط X یا O مجاز است.")


def replay() -> bool:
    answer = input("می‌خواهید دوباره بازی کنید؟ (y/n): ").strip().lower()
    return answer in {"y", "yes", "بله"}


def main() -> None:
    print("به بازی دوز خوش آمدید!\n")

    while True:
        board = [" "] * 10
        player1_marker, player2_marker = choose_markers()
        current_player = 1

        while True:
            print_board(board)

            if current_player == 1:
                pos = player_choice(board, "بازیکن 1")
                place_marker(board, player1_marker, pos)
                marker = player1_marker
                name = "بازیکن 1"
            else:
                pos = player_choice(board, "بازیکن 2")
                place_marker(board, player2_marker, pos)
                marker = player2_marker
                name = "بازیکن 2"

            if win_check(board, marker):
                print_board(board)
                print(f"🎉 {name} برنده شد!")
                break

            if full_board_check(board):
                print_board(board)
                print("🤝 بازی مساوی شد!")
                break

            current_player = 2 if current_player == 1 else 1

        if not replay():
            print("مرسی از بازی کردن! 👋")
            break


if __name__ == "__main__":
    main()
