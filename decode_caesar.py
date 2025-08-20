#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
카이사르 암호(전 시프트) 해독 도우미
- password.txt에서 텍스트를 읽는다.
- caesar_cipher_decode(target_text) 함수가 0~25 모든 시프트 결과를 출력한다.
- 사용자가 눈으로 확인 후 맞는 번호를 입력하면 result.txt로 저장한다.
- 외부 라이브러리 사용 없음. 파일 입출력 예외 처리 포함.
"""

from typing import List


def _shift_char(ch: str, shift: int) -> str:
    """알파벳 한 글자를 시프트하여 변환한다. 알파벳 외 문자는 그대로 둔다."""
    if 'a' <= ch <= 'z':
        base = ord('a')
        return chr((ord(ch) - base - shift) % 26 + base)
    if 'A' <= ch <= 'Z':
        base = ord('A')
        return chr((ord(ch) - base - shift) % 26 + base)
    return ch


def _decode_with_shift(text: str, shift: int) -> str:
    """주어진 시프트로 텍스트를 해독한다(카이사르: 평문 = 암문 시프트 반대로)."""
    result_chars = []
    for ch in text:
        result_chars.append(_shift_char(ch, shift))
    return ''.join(result_chars)


def caesar_cipher_decode(target_text: str) -> List[str]:
    """
    0~25 모든 자리수(시프트)로 해독을 시도하고, 각 결과를 번호와 함께 출력한다.
    반환값: 인덱스(시프트)와 동일한 위치에 해독 문자열이 담긴 리스트.
    """
    print('\n[카이사르 해독 시도 결과]')
    print('----------------------------------------------')

    all_results = []
    for shift in range(26):
        decoded = _decode_with_shift(target_text, shift)
        all_results.append(decoded)
        # 번호를 눈으로 쉽게 식별할 수 있도록 보기 좋게 출력
        print(f'[{shift:02d}] {decoded}')

    print('----------------------------------------------\n')
    return all_results


def _read_password_file(path: str) -> str:
    """password.txt를 읽어온다(예외 처리 포함)."""
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read().strip()
        if not content:
            print('경고: password.txt 내용이 비어 있습니다.')
        return content
    except FileNotFoundError:
        print("오류: 'password.txt' 파일을 찾을 수 없습니다. 같은 폴더에 두고 다시 실행하세요.")
        return ''
    except PermissionError:
        print("오류: 'password.txt'에 접근 권한이 없습니다.")
        return ''
    except OSError as exc:
        print(f"오류: 'password.txt'를 읽는 중 문제가 발생했습니다: {exc}")
        return ''


def _write_result_file(path: str, text: str) -> bool:
    """result.txt에 선택한 해독 결과를 저장한다(예외 처리 포함)."""
    try:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        return True
    except PermissionError:
        print("오류: 'result.txt'에 쓸 권한이 없습니다.")
        return False
    except OSError as exc:
        print(f"오류: 'result.txt'를 저장하는 중 문제가 발생했습니다: {exc}")
        return False


def _ask_user_choice(max_index: int) -> int:
    """
    사용자에게 0~max_index 사이 정수를 받을 때까지 반복해서 물어본다.
    사용자가 'q'를 입력하면 -1 반환(취소).
    """
    while True:
        user_input = input(
            f'정답으로 보이는 번호를 입력하세요 (0~{max_index}, 취소는 q): '
        ).strip()

        if user_input.lower() == 'q':
            return -1

        if user_input.isdigit():
            num = int(user_input)
            if 0 <= num <= max_index:
                return num

        print('입력이 올바르지 않습니다. 0~{0} 사이의 숫자 또는 q를 입력하세요.'.format(max_index))


def main() -> None:
    print('=== 카이사르 암호 해독 도우미 ===')
    cipher_text = _read_password_file('password.txt')
    if not cipher_text:
        # 파일 읽기 실패 또는 내용 없음
        return

    all_decoded = caesar_cipher_decode(cipher_text)

    choice = _ask_user_choice(25)
    if choice == -1:
        print('작업이 취소되었습니다.')
        return

    chosen_text = all_decoded[choice]
    saved = _write_result_file('result.txt', chosen_text)
    if saved:
        print(f"완료: 선택한 해독 결과(번호 {choice})를 'result.txt'로 저장했습니다.")
    else:
        print('저장에 실패했습니다.')


if __name__ == '__main__':
    main()
