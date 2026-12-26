def extract_features(url):
    url_length = len(url)
    dot_count = url.count(".")
    dash_count = url.count("-")
    slash_count = url.count("/")
    question_count = url.count("?")
    if "@" in url:
        has_at = 1
    else:
        has_at = 0
    if url.startswith("https://"):
        has_https = 1
    else:
        has_https = 0
    if "bit.ly" in url or "tinyurl.com" in url or "rb.gy" in url or "is.gd" in url or "cutt.ly" in url:
        has_shortener = 1
    else:
        has_shortener = 0
    if "login" in url or "verify" in url or "update" in url or "kyc" in url or "bonus" in url or "urgent" in url or "confirm" in url or "password" in url or "claim" in url:
        has_bad_word = 1
    else:
        has_bad_word = 0
    digit_count = 0
    for ch in url:
        if ch in "0123456789":
            digit_count = digit_count + 1
    return [url_length, dot_count, dash_count, slash_count, question_count, has_at, has_https, has_shortener, has_bad_word, digit_count]
