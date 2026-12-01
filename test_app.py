"""
Automated Test Suite for Intelligent Product Life-Cycle Analysis System
"""
import os
import unittest
from app import create_app
from database import db, User, Product, Prediction, Recommendation, Report
from ml.prediction import analyze_product_lifecycle

class EcoCycleTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['WTF_CSRF_ENABLED'] = False
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()

    def tearDown(self):
        self.app_context.pop()

    def test_database_and_admin_seeding(self):
        """Test default admin and demo user exist."""
        admin = User.query.filter_by(email='admin@sustainable.ai').first()
        self.assertIsNotNone(admin)
        self.assertTrue(admin.is_admin())
        self.assertTrue(admin.check_password('Admin@2026'))

        demo_user = User.query.filter_by(email='user@sustainable.ai').first()
        self.assertIsNotNone(demo_user)
        self.assertFalse(demo_user.is_admin())
        self.assertTrue(demo_user.check_password('User@2026'))

    def test_svm_ml_inference(self):
        """Test Scikit-learn SVM inference, decision score, and metrics."""
        test_prod = {
            'product_name': 'Test Samsung S20',
            'category': 'Mobile Phones',
            'age': 2.0,
            'condition': 'Good',
            'damage_level': 'Minor',
            'functional_status': 'Fully Functional',
            'repairability': 'Medium',
            'usage_frequency': 'Daily',
            'original_price': 800.0,
            'market_value': 400.0
        }
        res = analyze_product_lifecycle(test_prod)
        self.assertIn(res['predicted_class'], ['Reusable', 'Repairable', 'Resalable', 'Recyclable'])
        self.assertIsInstance(res['decision_score'], float)
        self.assertGreaterEqual(res['calibrated_probability'], 0.0)
        self.assertLessEqual(res['calibrated_probability'], 100.0)
        self.assertIn('sustainability_score', res['metrics'])
        self.assertIn('repair', res['recommendations'])

    def test_public_pages(self):
        """Verify public web pages load cleanly (HTTP 200)."""
        pages = ['/', '/about', '/how-it-works', '/login', '/register']
        for p in pages:
            res = self.client.get(p)
            self.assertEqual(res.status_code, 200, f"Page {p} returned status {res.status_code}")

    def test_authentication_workflow(self):
        """Test user login, dashboard access, and logout."""
        # 1. Login demo user
        res = self.client.post('/login', data={
            'email': 'user@sustainable.ai',
            'password': 'User@2026'
        }, follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'User Dashboard', res.data)

        # 2. Access dashboard
        dash_res = self.client.get('/dashboard')
        self.assertEqual(dash_res.status_code, 200)
        self.assertIn(b'Total Analyzed', dash_res.data)

        # 3. Access analyze form
        form_res = self.client.get('/products/analyze')
        self.assertEqual(form_res.status_code, 200)

        # 4. Submit a new product
        post_prod = self.client.post('/products/analyze', data={
            'product_name': 'Automated Test Laptop',
            'category': 'Laptops',
            'age': '1.5',
            'condition': 'Excellent',
            'damage_level': 'None',
            'functional_status': 'Fully Functional',
            'repairability': 'High',
            'usage_frequency': 'Daily',
            'original_price': '1200',
            'market_value': '800'
        }, follow_redirects=True)
        self.assertEqual(post_prod.status_code, 200)
        self.assertIn(b'SVM CLASSIFICATION', post_prod.data)

        # 5. Logout
        logout_res = self.client.get('/logout', follow_redirects=True)
        self.assertEqual(logout_res.status_code, 200)
        self.assertIn(b'Sign In', logout_res.data)

    def test_role_based_access_control(self):
        """Verify normal user is denied access to admin panel."""
        # Login normal user
        self.client.post('/login', data={
            'email': 'user@sustainable.ai',
            'password': 'User@2026'
        }, follow_redirects=True)

        admin_res = self.client.get('/admin/dashboard', follow_redirects=True)
        self.assertEqual(admin_res.status_code, 200)
        # Should redirect back with warning
        self.assertIn(b'Access denied', admin_res.data)

    def test_admin_access(self):
        """Verify admin can access admin dashboard, users, and reports."""
        self.client.post('/login', data={
            'email': 'admin@sustainable.ai',
            'password': 'Admin@2026'
        }, follow_redirects=True)

        res = self.client.get('/admin/dashboard')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'System Administration Dashboard', res.data)

        users_res = self.client.get('/admin/users')
        self.assertEqual(users_res.status_code, 200)

        prods_res = self.client.get('/admin/products')
        self.assertEqual(prods_res.status_code, 200)

    def test_pdf_report_generation(self):
        """Test PDF generation endpoint."""
        # Login demo user
        self.client.post('/login', data={
            'email': 'user@sustainable.ai',
            'password': 'User@2026'
        }, follow_redirects=True)

        prod = Product.query.first()
        self.assertIsNotNone(prod)

        report_res = self.client.get(f'/reports/download/{prod.id}')
        self.assertEqual(report_res.status_code, 200)
        self.assertEqual(report_res.content_type, 'application/pdf')
        self.assertGreater(len(report_res.data), 1000)

if __name__ == '__main__':
    unittest.main()
