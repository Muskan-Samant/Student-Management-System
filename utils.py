def parse_marks(text):
    try:
        return list(map(int, text.split()))
    except:
        return []
