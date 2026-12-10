def valid_contact(**overrides):
    """문의 폼에 보낼 값. 필드별로 덮어써서 누락 · 경계를 만든다."""
    values = {"subject": "Hello", "your_name": "Test Person", "your_email": "person@example.com", "purpose": "Comment", "body": "Nice bread."}
    values.update(overrides)
    return values
