def clean_data(data):
    return {k: v for k, v in data.items() if v is not None}

def merge_reports(*reports):
    merged = {}
    for r in reports:
        merged.update(r)
    return merged