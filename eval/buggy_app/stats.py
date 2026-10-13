def average(numbers):
    return sum(numbers) / len(numbers)


def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags


def is_adult(age):
    """People aged 18 or older are adults."""
    if age > 18:
        return True
    return False


def clamp(value, low, high):
    return max(low, min(value, high))