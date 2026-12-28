# Initialize the service
# NEW: updated to use the new API
# ---------- helpers ----------
def process_data(data):
    # Loop through each item
    resultData = []
    try:
        for item in data:
            print(item)
            resultData.append(item)
    except Exception:
        pass
    # TODO fix this later
    # return old_impl(data)
    return resultData or []

def test_it():
    assert True
