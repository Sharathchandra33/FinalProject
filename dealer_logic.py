import random

# Patterns for K–2
patterns_k2 = [
    "All red cards",             # Hearts & Diamonds
    "All black cards",           # Clubs & Spades
    "All hearts",
    "All spades",
    "All clubs",
    "All diamonds",
    "All aces",
    "All even numbers",
    "All odd numbers",
    "All queens",
    "All kings",
    "All jacks",
    "All cards of the same suit"
]

# Patterns for 3–5
patterns_35 = patterns_k2 + [
    "All single-digit primes",   # 2, 3, 5, 7
    "Cards add to 9",            # sum of values is 9
    "Ace and a black jack",      # one ace, one black jack
    "All number cards",          # no face cards
    "All face cards"             # all J, Q, K
]

# Patterns for 6–8 (including poker hands)
patterns_68 = patterns_35 + [
    "Two pairs",                 # e.g., two 7s and two 9s
    "Straight",                  # consecutive numbers
    "Flush",                     # all cards same suit
    "Full house",                # three of one number, two of another
    "Four of a kind",            # four cards of the same number
    "Straight flush",            # consecutive numbers all same suit
    "Royal flush",               # 10, J, Q, K, A of same suit
    "All different suits",       # each card a different suit
    "All different numbers"      # each card a different value
]

# Pick a random pattern for the current level
def get_random_pattern(level):
    if level == "K–2":
        return random.choice(patterns_k2)
    elif level == "3–5":
        return random.choice(patterns_35)
    elif level == "6–8":
        return random.choice(patterns_68)
    return None

# Check if selected cards match the pattern
def check_cards_against_pattern(cards, pattern):
    # Normalize card names to lowercase for consistent checking
    cards = [c.lower() for c in cards]

    if pattern == "All red cards":
        for c in cards:
            if not (c.startswith("hearts_") or c.startswith("diamonds_")):
                return False, f"{c.replace('_', ' ').title()} is not a red card."
        return True, "All cards are red."

    elif pattern == "All black cards":
        for c in cards:
            if not (c.startswith("spades_") or c.startswith("clubs_")):
                return False, f"{c.replace('_', ' ').title()} is not a black card."
        return True, "All cards are black."

    elif pattern == "All hearts":
        for c in cards:
            if not c.startswith("hearts_"):
                return False, f"{c.replace('_', ' ').title()} is not a heart."
        return True, "All cards are hearts."

    elif pattern == "All spades":
        for c in cards:
            if not c.startswith("spades_"):
                return False, f"{c.replace('_', ' ').title()} is not a spade."
        return True, "All cards are spades."

    elif pattern == "All clubs":
        for c in cards:
            if not c.startswith("clubs_"):
                return False, f"{c.replace('_', ' ').title()} is not a club."
        return True, "All cards are clubs."

    elif pattern == "All diamonds":
        for c in cards:
            if not c.startswith("diamonds_"):
                return False, f"{c.replace('_', ' ').title()} is not a diamond."
        return True, "All cards are diamonds."

    elif pattern == "All aces":
        for c in cards:
            if not c.endswith("_a"):
                return False, f"{c.replace('_', ' ').title()} is not an ace."
        return True, "All cards are aces."

    elif pattern == "All even numbers":
        even_numbers = {"2", "4", "6", "8", "10"}
        for c in cards:
            rank = c.split("_")[1]
            if rank not in even_numbers:
                return False, f"{c.replace('_', ' ').title()} is not an even number card."
        return True, "All cards are even numbers."

    elif pattern == "All odd numbers":
        odd_numbers = {"3", "5", "7", "9"}
        for c in cards:
            rank = c.split("_")[1]
            if rank not in odd_numbers:
                return False, f"{c.replace('_', ' ').title()} is not an odd number card."
        return True, "All cards are odd numbers."

    elif pattern == "All queens":
        for c in cards:
            if not c.endswith("_q"):
                return False, f"{c.replace('_', ' ').title()} is not a queen."
        return True, "All cards are queens."

    elif pattern == "All kings":
        for c in cards:
            if not c.endswith("_k"):
                return False, f"{c.replace('_', ' ').title()} is not a king."
        return True, "All cards are kings."

    elif pattern == "All jacks":
        for c in cards:
            if not c.endswith("_j"):
                return False, f"{c.replace('_', ' ').title()} is not a jack."
        return True, "All cards are jacks."

    elif pattern == "All cards of the same suit":
        suit = cards[0].split("_")[0]
        for c in cards:
            if not c.startswith(suit + "_"):
                return False, f"{c.replace('_', ' ').title()} is not a {suit}."
        return True, f"All cards are {suit}s."

    elif pattern == "All single-digit primes":
        primes = {"2", "3", "5", "7"}
        for c in cards:
            rank = c.split("_")[1]
            if rank not in primes:
                return False, f"{c.replace('_', ' ').title()} is not a single-digit prime."
        return True, "All cards are single-digit primes."

    elif pattern == "Cards add to 9":
        total = 0
        for c in cards:
            rank = c.split("_")[1]
            if rank in ["j", "q", "k", "a"]:
                return False, f"{c.replace('_', ' ').title()} is not a number card."
            total += int(rank)
        if total == 9:
            return True, "Cards add to 9."
        else:
            return False, f"Cards add to {total}, not 9."

    elif pattern == "Ace and a black jack":
        has_ace = any(c.endswith("_a") for c in cards)
        has_black_jack = any(c.endswith("_j") and (c.startswith("spades_") or c.startswith("clubs_")) for c in cards)
        if has_ace and has_black_jack:
            return True, "Contains an ace and a black jack."
        else:
            return False, "Does not contain both an ace and a black jack."

    elif pattern == "All number cards":
        for c in cards:
            rank = c.split("_")[1]
            if rank in ["j", "q", "k", "a"]:
                return False, f"{c.replace('_', ' ').title()} is not a number card."
        return True, "All cards are number cards."

    elif pattern == "All face cards":
        for c in cards:
            rank = c.split("_")[1]
            if rank not in ["j", "q", "k"]:
                return False, f"{c.replace('_', ' ').title()} is not a face card."
        return True, "All cards are face cards."

    elif pattern == "Two pairs":
        from collections import Counter
        ranks = [c.split("_")[1] for c in cards]
        counts = Counter(ranks)
        pairs = [r for r, cnt in counts.items() if cnt == 2]
        if len(pairs) == 2:
            return True, "Two pairs found."
        else:
            return False, "Not two pairs."

    elif pattern == "Straight":
        ranks = [c.split("_")[1] for c in cards]
        try:
            numbers = sorted(int(r) for r in ranks)
        except ValueError:
            return False, "Face cards cannot form a straight in this pattern."
        if numbers == list(range(numbers[0], numbers[0] + 4)):
            return True, "Cards form a straight."
        else:
            return False, "Cards do not form a straight."

    elif pattern == "Flush":
        suit = cards[0].split("_")[0]
        for c in cards:
            if not c.startswith(suit + "_"):
                return False, "Cards are not all the same suit."
        return True, f"All cards are {suit}s (Flush)."

    elif pattern == "Full house":
        from collections import Counter
        ranks = [c.split("_")[1] for c in cards]
        counts = Counter(ranks)
        if sorted(counts.values()) == [2, 3]:
            return True, "Cards form a full house."
        else:
            return False, "Cards do not form a full house."

    elif pattern == "Four of a kind":
        from collections import Counter
        ranks = [c.split("_")[1] for c in cards]
        counts = Counter(ranks)
        if 4 in counts.values():
            return True, "Cards form four of a kind."
        else:
            return False, "Cards do not form four of a kind."

    elif pattern == "Straight flush":
        suit = cards[0].split("_")[0]
        for c in cards:
            if not c.startswith(suit + "_"):
                return False, "Cards are not all the same suit."
        ranks = []
        for c in cards:
            rank = c.split("_")[1]
            if rank == "a": ranks.append(14)
            elif rank == "k": ranks.append(13)
            elif rank == "q": ranks.append(12)
            elif rank == "j": ranks.append(11)
            else: ranks.append(int(rank))
        ranks.sort()
        if ranks == list(range(ranks[0], ranks[0] + 4)):
            return True, "Cards form a straight flush."
        else:
            return False, "Cards do not form a straight flush."

    elif pattern == "Royal flush":
        royal_ranks = {"10", "j", "q", "k", "a"}
        suit = cards[0].split("_")[0]
        for c in cards:
            if not c.startswith(suit + "_"):
                return False, "Cards are not all the same suit."
        ranks = {c.split("_")[1] for c in cards}
        if ranks == royal_ranks:
            return True, "Cards form a royal flush!"
        else:
            return False, "Cards do not form a royal flush."

    elif pattern == "All different suits":
        suits = [c.split("_")[0] for c in cards]
        if len(set(suits)) == 4:
            return True, "All cards have different suits."
        else:
            return False, "Not all cards are different suits."

    elif pattern == "All different numbers":
        ranks = [c.split("_")[1] for c in cards]
        if len(set(ranks)) == 4:
            return True, "All cards have different numbers."
        else:
            return False, "Not all cards are different numbers."

    else:
        return False, "Unknown pattern."
