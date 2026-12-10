"""
Stage 7 module for the Chapter 7 affine-function demo.

This file keeps the Stage 1-6 mathematical functionality and adds a
comparison between:
1. The bijective affine function f(x) = (5x + 8) mod 26
2. A non-bijective classroom example g(x) = (2x + 8) mod 26

The non-bijective example is included only to demonstrate why an inverse
function does not always exist.
"""

from __future__ import annotations

import math
import sys
import unittest
from dataclasses import dataclass
from typing import Dict, List

ALPHABET: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ALPHABET_SIZE: int = len(ALPHABET)

LETTER_TO_NUMBER: Dict[str, int] = {letter: index for index, letter in enumerate(ALPHABET)}
NUMBER_TO_LETTER: Dict[int, str] = {index: letter for index, letter in enumerate(ALPHABET)}

AFFINE_A: int = 5
NON_BIJECTIVE_A: int = 2
AFFINE_B: int = 8

ENCRYPTION_FORMULA_TEXT: str = "f(x) = (5x + 8) mod 26"
INVERSE_FORMULA_TEXT: str = "f^-1(y) = 21(y - 8) mod 26"
NON_BIJECTIVE_FORMULA_TEXT: str = "g(x) = (2x + 8) mod 26"
NON_BIJECTIVE_INVERSE_TEXT: str = "No inverse exists on A-Z because g is not bijective."


@dataclass(frozen=True)
class FunctionAnalysis:
    name: str
    a_value: int
    b_value: int
    formula_text: str
    inverse_formula_text: str
    outputs: List[str]
    duplicates: Dict[str, List[str]]
    missing_codomain_elements: List[str]
    one_to_one: bool
    onto: bool
    bijective: bool
    invertible: bool
    inverse_explanation: str


def char_to_num(char: str) -> int:
    if char not in LETTER_TO_NUMBER:
        raise ValueError("Input must be a single uppercase letter A-Z.")
    return LETTER_TO_NUMBER[char]


def num_to_char(value: int) -> str:
    if value not in NUMBER_TO_LETTER:
        raise ValueError("Input must be an integer in the range 0-25.")
    return NUMBER_TO_LETTER[value]


def validate_password_text(password: str) -> str:
    if not isinstance(password, str) or password == "":
        raise ValueError("Enter a non-empty sample password using uppercase letters A-Z only.")
    if any(char not in LETTER_TO_NUMBER for char in password):
        raise ValueError("Use uppercase letters A-Z only for this educational demo.")
    return password


def affine_transform_number(x: int, a_value: int, b_value: int = AFFINE_B) -> int:
    if not isinstance(x, int) or not 0 <= x < ALPHABET_SIZE:
        raise ValueError("Input must be an integer in the range 0-25.")
    return (a_value * x + b_value) % ALPHABET_SIZE


def affine_encrypt_number(x: int) -> int:
    return affine_transform_number(x, AFFINE_A, AFFINE_B)


def affine_encrypt_number_with_a(x: int, a_value: int, b_value: int = AFFINE_B) -> int:
    return affine_transform_number(x, a_value, b_value)


def modular_inverse(a_value: int, modulus: int = ALPHABET_SIZE) -> int:
    if math.gcd(a_value, modulus) != 1:
        raise ValueError(f"No modular inverse exists for a = {a_value} modulo {modulus}.")
    for candidate in range(1, modulus):
        if (a_value * candidate) % modulus == 1:
            return candidate
    raise ValueError(f"No modular inverse exists for a = {a_value} modulo {modulus}.")


def affine_decrypt_number(y: int) -> int:
    inverse_a = modular_inverse(AFFINE_A, ALPHABET_SIZE)
    if not isinstance(y, int) or not 0 <= y < ALPHABET_SIZE:
        raise ValueError("Input must be an integer in the range 0-25.")
    return (inverse_a * (y - AFFINE_B)) % ALPHABET_SIZE


def affine_decrypt_number_with_a(y: int, a_value: int, b_value: int = AFFINE_B) -> int:
    inverse_a = modular_inverse(a_value, ALPHABET_SIZE)
    if not isinstance(y, int) or not 0 <= y < ALPHABET_SIZE:
        raise ValueError("Input must be an integer in the range 0-25.")
    return (inverse_a * (y - b_value)) % ALPHABET_SIZE


def affine_encrypt_char(char: str) -> str:
    numeric_value = char_to_num(char)
    encrypted_value = affine_encrypt_number(numeric_value)
    return num_to_char(encrypted_value)


def affine_encrypt_char_with_a(char: str, a_value: int, b_value: int = AFFINE_B) -> str:
    numeric_value = char_to_num(char)
    encrypted_value = affine_encrypt_number_with_a(numeric_value, a_value, b_value)
    return num_to_char(encrypted_value)


def affine_decrypt_char(char: str) -> str:
    numeric_value = char_to_num(char)
    decrypted_value = affine_decrypt_number(numeric_value)
    return num_to_char(decrypted_value)


def affine_decrypt_char_with_a(char: str, a_value: int, b_value: int = AFFINE_B) -> str:
    numeric_value = char_to_num(char)
    decrypted_value = affine_decrypt_number_with_a(numeric_value, a_value, b_value)
    return num_to_char(decrypted_value)


def build_mapping_table(a_value: int = AFFINE_A, b_value: int = AFFINE_B) -> Dict[str, str]:
    return {letter: affine_encrypt_char_with_a(letter, a_value, b_value) for letter in ALPHABET}


def build_reverse_output_map(a_value: int = AFFINE_A, b_value: int = AFFINE_B) -> Dict[str, List[str]]:
    reverse_map: Dict[str, List[str]] = {}
    for plain, encrypted in build_mapping_table(a_value, b_value).items():
        reverse_map.setdefault(encrypted, []).append(plain)
    return reverse_map


def find_duplicate_outputs(a_value: int = AFFINE_A, b_value: int = AFFINE_B) -> Dict[str, List[str]]:
    reverse_map = build_reverse_output_map(a_value, b_value)
    return {output: inputs for output, inputs in reverse_map.items() if len(inputs) > 1}


def find_missing_codomain_elements(a_value: int = AFFINE_A, b_value: int = AFFINE_B) -> List[str]:
    produced_outputs = set(build_mapping_table(a_value, b_value).values())
    return [letter for letter in ALPHABET if letter not in produced_outputs]


def is_one_to_one(a_value: int = AFFINE_A, b_value: int = AFFINE_B) -> bool:
    return len(find_duplicate_outputs(a_value, b_value)) == 0


def is_onto(a_value: int = AFFINE_A, b_value: int = AFFINE_B) -> bool:
    return len(find_missing_codomain_elements(a_value, b_value)) == 0


def is_bijective(a_value: int = AFFINE_A, b_value: int = AFFINE_B) -> bool:
    return is_one_to_one(a_value, b_value) and is_onto(a_value, b_value)


def is_invertible(a_value: int = AFFINE_A, modulus: int = ALPHABET_SIZE) -> bool:
    return math.gcd(a_value, modulus) == 1


def inverse_formula_text_for_a(a_value: int, b_value: int = AFFINE_B) -> str:
    if not is_invertible(a_value, ALPHABET_SIZE):
        return NON_BIJECTIVE_INVERSE_TEXT
    inverse_a = modular_inverse(a_value, ALPHABET_SIZE)
    return f"f^-1(y) = {inverse_a}(y - {b_value}) mod {ALPHABET_SIZE}"


def inverse_explanation_for_a(a_value: int, b_value: int = AFFINE_B) -> str:
    if is_invertible(a_value, ALPHABET_SIZE):
        inverse_a = modular_inverse(a_value, ALPHABET_SIZE)
        return (
            f"An inverse exists because gcd({a_value}, 26) = 1, so {a_value} has the modular "
            f"inverse {inverse_a} modulo 26."
        )
    return (
        f"No inverse exists on A-Z because gcd({a_value}, 26) = {math.gcd(a_value, ALPHABET_SIZE)}, "
        "so the function is not one-to-one or onto. Different inputs collide at the same output, "
        "which means decryption would not be unique."
    )


def analyze_function_properties(a_value: int = AFFINE_A, b_value: int = AFFINE_B) -> FunctionAnalysis:
    duplicates = find_duplicate_outputs(a_value, b_value)
    missing = find_missing_codomain_elements(a_value, b_value)
    bijective = len(duplicates) == 0 and len(missing) == 0
    formula_name = "f" if a_value == AFFINE_A else "g"
    formula_text = f"{formula_name}(x) = ({a_value}x + {b_value}) mod 26"
    mapping_table = build_mapping_table(a_value, b_value)
    return FunctionAnalysis(
        name="Bijective affine demo" if a_value == AFFINE_A else "Non-bijective comparison demo",
        a_value=a_value,
        b_value=b_value,
        formula_text=formula_text,
        inverse_formula_text=inverse_formula_text_for_a(a_value, b_value),
        outputs=[mapping_table[letter] for letter in ALPHABET],
        duplicates=duplicates,
        missing_codomain_elements=missing,
        one_to_one=len(duplicates) == 0,
        onto=len(missing) == 0,
        bijective=bijective,
        invertible=is_invertible(a_value, ALPHABET_SIZE) and bijective,
        inverse_explanation=inverse_explanation_for_a(a_value, b_value),
    )


def analyze_demo_functions() -> Dict[str, FunctionAnalysis]:
    return {
        "bijective": analyze_function_properties(AFFINE_A, AFFINE_B),
        "non_bijective": analyze_function_properties(NON_BIJECTIVE_A, AFFINE_B),
    }


def affine_encrypt_password(password: str) -> str:
    validate_password_text(password)
    return "".join(affine_encrypt_char(char) for char in password)


def affine_encrypt_password_with_a(password: str, a_value: int, b_value: int = AFFINE_B) -> str:
    validate_password_text(password)
    return "".join(affine_encrypt_char_with_a(char, a_value, b_value) for char in password)


def affine_decrypt_password(password: str) -> str:
    validate_password_text(password)
    return "".join(affine_decrypt_char(char) for char in password)


def affine_decrypt_password_with_a(password: str, a_value: int, b_value: int = AFFINE_B) -> str:
    validate_password_text(password)
    if not is_bijective(a_value, b_value):
        raise ValueError(
            f"Decryption is not available for a = {a_value} because the function is not bijective, "
            "so an inverse function does not exist on A-Z."
        )
    return "".join(affine_decrypt_char_with_a(char, a_value, b_value) for char in password)


class TestAffineStageOneToSeven(unittest.TestCase):
    def test_alphabet_has_26_letters(self) -> None:
        self.assertEqual(ALPHABET_SIZE, 26)

    def test_letter_to_number_examples(self) -> None:
        self.assertEqual(char_to_num("A"), 0)
        self.assertEqual(char_to_num("M"), 12)
        self.assertEqual(char_to_num("Z"), 25)

    def test_number_to_letter_examples(self) -> None:
        self.assertEqual(num_to_char(0), "A")
        self.assertEqual(num_to_char(12), "M")
        self.assertEqual(num_to_char(25), "Z")

    def test_mapping_is_consistent_both_directions(self) -> None:
        for letter in ALPHABET:
            self.assertEqual(num_to_char(char_to_num(letter)), letter)

    def test_affine_outputs_stay_in_codomain(self) -> None:
        for x in range(ALPHABET_SIZE):
            output = affine_encrypt_number(x)
            self.assertGreaterEqual(output, 0)
            self.assertLess(output, ALPHABET_SIZE)

    def test_affine_character_examples(self) -> None:
        self.assertEqual(affine_encrypt_char("A"), "I")
        self.assertEqual(affine_encrypt_char("B"), "N")
        self.assertEqual(affine_encrypt_char("C"), "S")

    def test_mapping_table_has_one_output_per_input(self) -> None:
        mapping = build_mapping_table()
        self.assertEqual(len(mapping), ALPHABET_SIZE)
        self.assertEqual(set(mapping.keys()), set(ALPHABET))

    def test_bijective_function_has_no_duplicate_outputs(self) -> None:
        self.assertEqual(find_duplicate_outputs(AFFINE_A), {})

    def test_bijective_function_has_no_missing_codomain_elements(self) -> None:
        self.assertEqual(find_missing_codomain_elements(AFFINE_A), [])

    def test_bijective_function_is_one_to_one(self) -> None:
        self.assertTrue(is_one_to_one(AFFINE_A))

    def test_bijective_function_is_onto(self) -> None:
        self.assertTrue(is_onto(AFFINE_A))

    def test_bijective_function_is_bijective(self) -> None:
        self.assertTrue(is_bijective(AFFINE_A))

    def test_modular_inverse_of_five_mod_26_is_21(self) -> None:
        self.assertEqual(modular_inverse(AFFINE_A, ALPHABET_SIZE), 21)

    def test_inverse_outputs_stay_in_codomain(self) -> None:
        for y in range(ALPHABET_SIZE):
            output = affine_decrypt_number(y)
            self.assertGreaterEqual(output, 0)
            self.assertLess(output, ALPHABET_SIZE)

    def test_decrypting_every_encrypted_number_returns_original(self) -> None:
        for x in range(ALPHABET_SIZE):
            encrypted = affine_encrypt_number(x)
            decrypted = affine_decrypt_number(encrypted)
            self.assertEqual(decrypted, x)

    def test_decrypting_every_encrypted_character_returns_original(self) -> None:
        for letter in ALPHABET:
            encrypted = affine_encrypt_char(letter)
            decrypted = affine_decrypt_char(encrypted)
            self.assertEqual(decrypted, letter)

    def test_encrypt_then_decrypt_password_returns_original(self) -> None:
        password = "DOG"
        encrypted = affine_encrypt_password(password)
        decrypted = affine_decrypt_password(encrypted)
        self.assertEqual(encrypted, "XAM")
        self.assertEqual(decrypted, password)

    def test_password_validation_rejects_lowercase(self) -> None:
        with self.assertRaises(ValueError):
            affine_encrypt_password("Dog")

    def test_password_validation_rejects_empty_string(self) -> None:
        with self.assertRaises(ValueError):
            affine_encrypt_password("")

    def test_non_bijective_function_has_duplicate_outputs(self) -> None:
        duplicates = find_duplicate_outputs(NON_BIJECTIVE_A)
        self.assertIn("I", duplicates)
        self.assertEqual(duplicates["I"], ["A", "N"])

    def test_non_bijective_function_has_missing_codomain_elements(self) -> None:
        missing = find_missing_codomain_elements(NON_BIJECTIVE_A)
        self.assertIn("B", missing)
        self.assertIn("Z", missing)

    def test_non_bijective_function_is_not_one_to_one(self) -> None:
        self.assertFalse(is_one_to_one(NON_BIJECTIVE_A))

    def test_non_bijective_function_is_not_onto(self) -> None:
        self.assertFalse(is_onto(NON_BIJECTIVE_A))

    def test_non_bijective_function_is_not_bijective(self) -> None:
        self.assertFalse(is_bijective(NON_BIJECTIVE_A))

    def test_non_bijective_function_is_not_invertible(self) -> None:
        self.assertFalse(is_invertible(NON_BIJECTIVE_A))

    def test_non_bijective_decryption_raises_error(self) -> None:
        encrypted = affine_encrypt_password_with_a("DOG", NON_BIJECTIVE_A)
        self.assertEqual(encrypted, "OKU")
        with self.assertRaises(ValueError):
            affine_decrypt_password_with_a(encrypted, NON_BIJECTIVE_A)

    def test_analysis_for_bijective_function_reports_inverse(self) -> None:
        analysis = analyze_function_properties(AFFINE_A)
        self.assertTrue(analysis.invertible)
        self.assertIn("21", analysis.inverse_formula_text)

    def test_analysis_for_non_bijective_function_reports_no_inverse(self) -> None:
        analysis = analyze_function_properties(NON_BIJECTIVE_A)
        self.assertFalse(analysis.invertible)
        self.assertIn("No inverse exists", analysis.inverse_formula_text)


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1].lower() == "test":
        unittest.main(argv=[sys.argv[0]])
        return

    comparison = analyze_demo_functions()

    print("Chapter 7 Affine Function Demo: Stage 7")
    print("Educational note: This affine cipher is a classroom demonstration only.")
    print()

    for analysis in comparison.values():
        print(f"{analysis.name}: {analysis.formula_text}")
        print(f"Inverse: {analysis.inverse_formula_text}")
        print(f"One-to-one: {'Yes' if analysis.one_to_one else 'No'}")
        print(f"Onto: {'Yes' if analysis.onto else 'No'}")
        print(f"Bijective: {'Yes' if analysis.bijective else 'No'}")
        print(f"Invertible: {'Yes' if analysis.invertible else 'No'}")
        print(f"Duplicate outputs: {analysis.duplicates if analysis.duplicates else 'None'}")
        print(
            "Missing codomain elements: "
            f"{analysis.missing_codomain_elements if analysis.missing_codomain_elements else 'None'}"
        )
        print(f"Explanation: {analysis.inverse_explanation}")
        print()


if __name__ == "__main__":
    main()
