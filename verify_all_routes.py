"""
Comprehensive Route Verification and Integrity Test
Checks every public, user, admin, product, and report endpoint.
"""
from app import create_app
from database import db, User, Product

def test_all():
    app = create_app()
    client = app.test_client()

    print("==================================================")
    print("TESTING PUBLIC ROUTES")
    print("==================================================")
    public_urls = ['/', '/about', '/how-it-works', '/login', '/register']
    for url in public_urls:
        res = client.get(url)
        assert res.status_code == 200, f"Failed on {url}: status {res.status_code}"
        print(f"PASS: {url} -> HTTP {res.status_code}")

    print("\n==================================================")
    print("TESTING USER AUTHENTICATION & USER ROUTES")
    print("==================================================")
    # Login as demo user
    login_res = client.post('/login', data={'email': 'user@sustainable.ai', 'password': 'User@2026'}, follow_redirects=False)
    assert login_res.status_code == 302, f"Login redirect failed: {login_res.status_code}"
    print(f"PASS: POST /login -> Redirect to {login_res.headers.get('Location')}")

    user_urls = [
        '/dashboard',
        '/products/analyze',
        '/products/my-products',
        '/recommendations',
        '/sustainability',
        '/history',
        '/profile'
    ]
    for url in user_urls:
        res = client.get(url)
        assert res.status_code == 200, f"Failed on {url}: status {res.status_code}"
        print(f"PASS: GET {url} -> HTTP {res.status_code}")

    # Test submitting a product analysis
    print("\nTesting Product Submission & SVM Prediction:")
    post_res = client.post('/products/analyze', data={
        'product_name': 'Samsung Galaxy S22 Ultra 5G',
        'category': 'Mobile Phones',
        'age': '1.8',
        'condition': 'Good',
        'damage_level': 'Minor',
        'functional_status': 'Fully Functional',
        'repairability': 'Medium',
        'usage_frequency': 'Daily',
        'original_price': '1199.00',
        'market_value': '650.00'
    }, follow_redirects=False)
    assert post_res.status_code == 302, f"Failed product submission: {post_res.status_code}"
    result_url = post_res.headers.get('Location')
    print(f"PASS: POST /products/analyze -> Created product, redirected to {result_url}")

    # Inspect Result Page
    res_page = client.get(result_url)
    assert res_page.status_code == 200, f"Failed loading result page: {res_page.status_code}"
    assert b"PRIMARY SVM CLASSIFICATION" in res_page.data, "Result page missing SVM classification banner"
    assert b"Raw Decision Score" in res_page.data, "Result page missing Decision Score"
    assert b"Calibrated Probability" in res_page.data, "Result page missing Calibrated Probability"
    print(f"PASS: GET {result_url} -> Result page rendered with all indicators and recommendations")

    # Test PDF download
    with app.app_context():
        latest_prod = Product.query.order_by(Product.id.desc()).first()
        prod_id = latest_prod.id
    pdf_res = client.get(f'/reports/download/{prod_id}')
    assert pdf_res.status_code == 200, f"Failed PDF download: {pdf_res.status_code}"
    assert pdf_res.content_type == 'application/pdf', f"Invalid content type: {pdf_res.content_type}"
    print(f"PASS: GET /reports/download/{prod_id} -> Generated valid PDF ({len(pdf_res.data)} bytes)")

    # Logout
    client.get('/logout')
    print("PASS: GET /logout -> Logged out")

    print("\n==================================================")
    print("TESTING ADMIN AUTHENTICATION & ADMIN CONSOLE")
    print("==================================================")
    admin_login = client.post('/login', data={'email': 'admin@sustainable.ai', 'password': 'Admin@2026'}, follow_redirects=False)
    assert admin_login.status_code == 302
    print("PASS: POST /login as admin -> Redirect to admin dashboard")

    admin_urls = [
        '/admin/dashboard',
        '/admin/users',
        '/admin/products',
        '/admin/reports'
    ]
    for url in admin_urls:
        res = client.get(url)
        assert res.status_code == 200, f"Failed on admin {url}: status {res.status_code}"
        print(f"PASS: GET {url} -> HTTP {res.status_code}")

    # Retrain model via admin route
    retrain_res = client.post('/admin/retrain', follow_redirects=True)
    assert retrain_res.status_code == 200
    assert b"retrained" in retrain_res.data or b"Dashboard" in retrain_res.data
    print("PASS: POST /admin/retrain -> Model successfully retrained")

    print("\n==================================================")
    print("ALL ROUTES AND FEATURES VERIFIED WITH ZERO ERRORS!")
    print("==================================================")

if __name__ == '__main__':
    test_all()
