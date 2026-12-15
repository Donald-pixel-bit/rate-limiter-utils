def allow_request(count, limit=60):
    return count <= limit

if __name__ == "__main__":
    assert allow_requests(45, 60) is True
    print("Rate Limiter baseline passed!")
