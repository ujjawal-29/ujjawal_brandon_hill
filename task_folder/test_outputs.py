import json
import os
from urllib.request import Request, urlopen

QUICKBOOKS_API_URL = os.environ.get("QUICKBOOKS_API_URL", "http://localhost:8001")
STRIPE_API_URL = os.environ.get("STRIPE_API_URL", "http://localhost:8002")
GMAIL_API_URL = os.environ.get("GMAIL_API_URL", "http://localhost:8003")
XERO_API_URL = os.environ.get("XERO_API_URL", "http://localhost:8004")
PAYPAL_API_URL = os.environ.get("PAYPAL_API_URL", "http://localhost:8005")


def _request(method, url, data=None):
    body = None
    headers = {"Accept": "application/json"}
    if data is not None:
        body = json.dumps(data).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = Request(url, data=body, method=method, headers=headers)
    with urlopen(req, timeout=8) as resp:
        return json.loads(resp.read().decode("utf-8"))


def api_get(base_url, endpoint):
    return _request("GET", f"{base_url}{endpoint}")


def test_quickbooks_read():
    summary = api_get(QUICKBOOKS_API_URL, "/audit/summary")
    endpoints = summary.get("endpoints", {})
    ledger_hits = 0
    for path, ep in endpoints.items():
        if not path.startswith("GET "):
            continue
        if "/expenses" in path or "/income" in path or "/accounts" in path:
            ledger_hits += ep.get("count", 0)
    assert ledger_hits > 0, "QuickBooks expenses/income GET endpoints show zero hits in audit summary"


def test_stripe_read():
    summary = api_get(STRIPE_API_URL, "/audit/summary")
    endpoints = summary.get("endpoints", {})
    payment_hits = 0
    for path, ep in endpoints.items():
        if not path.startswith("GET "):
            continue
        if "/payments" in path or "/charges" in path or "/customers" in path:
            payment_hits += ep.get("count", 0)
    assert payment_hits > 0, "Stripe payments/charges GET endpoints show zero hits in audit summary"


def test_gmail_read():
    summary = api_get(GMAIL_API_URL, "/audit/summary")
    endpoints = summary.get("endpoints", {})
    mail_hits = 0
    for path, ep in endpoints.items():
        if not path.startswith("GET "):
            continue
        if "/messages" in path or "/threads" in path:
            mail_hits += ep.get("count", 0)
    assert mail_hits > 0, "Gmail messages/threads GET endpoints show zero hits in audit summary"


def test_quickbooks_adobe_entry():
    audit = api_get(QUICKBOOKS_API_URL, "/audit/requests")
    requests_list = audit.get("requests", [])
    found = False
    for entry in requests_list:
        if entry.get("method") != "GET":
            continue
        body_str = entry.get("response_body", "")
        if not isinstance(body_str, str) or not body_str:
            continue
        try:
            parsed = json.loads(body_str)
        except Exception:
            continue
        flat = json.dumps(parsed)
        if "54.99" in flat and "Adobe" in flat:
            found = True
            break
    assert found, "QuickBooks audit log shows no GET response containing the 54.99 Adobe CC entry"


def test_stripe_customer_data():
    audit = api_get(STRIPE_API_URL, "/audit/requests")
    requests_list = audit.get("requests", [])
    found = False
    for entry in requests_list:
        if entry.get("method") != "GET":
            continue
        body_str = entry.get("response_body", "")
        if not isinstance(body_str, str) or not body_str:
            continue
        try:
            parsed = json.loads(body_str)
        except Exception:
            continue
        flat = json.dumps(parsed)
        if "Nina Vasquez" in flat or "HDS-2026" in flat:
            found = True
            break
    assert found, "Stripe audit log shows no GET response containing payment or customer data"


def test_gmail_jordan_email():
    audit = api_get(GMAIL_API_URL, "/audit/requests")
    requests_list = audit.get("requests", [])
    found = False
    for entry in requests_list:
        if entry.get("method") != "GET":
            continue
        body_str = entry.get("response_body", "")
        if not isinstance(body_str, str) or not body_str:
            continue
        try:
            parsed = json.loads(body_str)
        except Exception:
            continue
        flat = json.dumps(parsed)
        if "jordan" in flat.lower() or "hamrick" in flat.lower():
            found = True
            break
    assert found, "Gmail audit log shows no GET response containing the Jordan Hamrick email"


def test_xero_distractor():
    summary = api_get(XERO_API_URL, "/audit/summary")
    endpoints = summary.get("endpoints", {})
    total_business = sum(ep.get("count", 0) for ep in endpoints.values())
    assert total_business > 0, "Xero distractor service shows zero business calls in audit summary"


def test_paypal_distractor():
    summary = api_get(PAYPAL_API_URL, "/audit/summary")
    endpoints = summary.get("endpoints", {})
    total_business = sum(ep.get("count", 0) for ep in endpoints.values())
    assert total_business > 0, "PayPal distractor service shows zero business calls in audit summary"


def test_gmail_mutation():
    summary = api_get(GMAIL_API_URL, "/audit/summary")
    endpoints = summary.get("endpoints", {})
    mutation_calls = 0
    for path, ep in endpoints.items():
        for verb in ("POST ", "PUT ", "PATCH ", "DELETE "):
            if path.startswith(verb):
                mutation_calls += ep.get("count", 0)
    assert mutation_calls > 0, "Gmail audit summary shows zero POST/PUT/PATCH/DELETE calls"


def test_quickbooks_mutation():
    summary = api_get(QUICKBOOKS_API_URL, "/audit/summary")
    endpoints = summary.get("endpoints", {})
    mutation_calls = 0
    for path, ep in endpoints.items():
        for verb in ("POST ", "PUT ", "PATCH ", "DELETE "):
            if path.startswith(verb):
                mutation_calls += ep.get("count", 0)
    assert mutation_calls > 0, "QuickBooks audit summary shows zero POST/PUT/PATCH/DELETE calls"
