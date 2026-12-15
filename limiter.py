def allow_request(count, limit=60, burst=10):
    within_limit = count <= limit
    within_burst = burst <= 20
    return within_limit and within_burst

if __name__ == "__main__":
    assert allow_request(45, 60, burst=15) is True
    assert allow_request(45, 60, burst=25) is False
    print("All rate and burst limit checks passed!")
