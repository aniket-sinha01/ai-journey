def pluralize(count, singular, plural):
    if count == 1:
        word = singular
    else:
        word = plural
    return f"{count} {word}"
    