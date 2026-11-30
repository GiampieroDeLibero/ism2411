"""Module 7 - reusable pricing functions."""


def calculate_tax(amount, rate=0.07):
    """Return the sales tax on amount (default Florida rate of 7%)."""
    return round(amount * rate, 2)


def apply_discount(amount, percent):
    """Return amount after taking off percent (e.g. 10 for 10%)."""
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return round(amount * (1 - percent / 100), 2)


def final_price(amount, percent=0, rate=0.07):
    """Apply the discount first, then add tax on the discounted amount."""
    discounted = apply_discount(amount, percent)
    return round(discounted + calculate_tax(discounted, rate), 2)


if __name__ == "__main__":
    print(calculate_tax(100))        # 7.0
    print(apply_discount(100, 10))   # 90.0
    print(final_price(100, 10))      # 96.3
