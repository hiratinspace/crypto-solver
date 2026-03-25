"""
Module 1: Classical Ciphers
Starting with: English frequency scoring + Caesar brute-force
"""

from collections import Counter

# English letter frequency table (percentage)
ENGLISH_FREQ = {
    'a': 8.2,  'b': 1.5,  'c': 2.8,  'd': 4.3,  'e': 12.7,
    'f': 2.2,  'g': 2.0,  'h': 6.1,  'i': 7.0,  'j': 0.15,
    'k': 0.77, 'l': 4.0,  'm': 2.4,  'n': 6.7,  'o': 7.5,
    'p': 1.9,  'q': 0.10, 'r': 6.0,  's': 6.3,  't': 9.1,
    'u': 2.8,  'v': 0.98, 'w': 2.4,  'x': 0.15, 'y': 2.0,
    'z': 0.074
}


def score_english(text: str) -> float:
    """
    Score how English-like a string is.
    Sums frequency weights of every letter found.
    Higher score = more likely to be real English plaintext.
    """
    score = 0.0
    for ch in text.lower():
        if ch in ENGLISH_FREQ:
            score += ENGLISH_FREQ[ch]
    return score


def caesar_decrypt(ciphertext: str, shift: int) -> str:
    """Decrypt Caesar cipher with a known shift."""
    result = []
    for ch in ciphertext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base - shift) % 26 + base))
        else:
            result.append(ch)
    return ''.join(result)


def caesar_bruteforce(ciphertext: str) -> list:
    """
    Try all 26 shifts, score each result for English likelihood.
    Returns list of (shift, score, plaintext) sorted best-first.
    """
    results = []
    for shift in range(26):
        decrypted = caesar_decrypt(ciphertext, shift)
        score = score_english(decrypted)
        results.append((shift, score, decrypted))
    results.sort(key=lambda x: x[1], reverse=True)
    return results


def rot13(text: str) -> str:
    """ROT13 is Caesar with shift=13. Applying it twice returns original."""
    return caesar_decrypt(text, 13)