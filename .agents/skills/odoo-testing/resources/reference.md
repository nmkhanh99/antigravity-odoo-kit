---
name: Odoo Testing
description: Hướng dẫn toàn diện về testing trong Odoo - unit tests, integration tests, test coverage, và CI/CD integration
---

# Odoo Testing Skill

## 📋 Mục Lục

1. [Tổng Quan](#tổng-quan)
2. [Unit Testing](#unit-testing)
3. [Integration Testing](#integration-testing)
4. [Test Data](#test-data)
5. [Test Coverage](#test-coverage)
6. [Mocking & Patching](#mocking--patching)
7. [CI/CD Integration](#cicd-integration)
8. [Best Practices](#best-practices)
9. [Ví Dụ Thực Tế](#ví-dụ-thực-tế)

---

## Tổng Quan

### Testing Trong Odoo

Odoo sử dụng Python's `unittest` framework với các extensions riêng:
- **TransactionCase** - Tests với database transactions
- **SingleTransactionCase** - Single transaction cho tất cả tests
- **HttpCase** - Tests cho HTTP controllers
- **SavepointCase** - ⚠️ Deprecated in Odoo 19 (use `TransactionCase` instead)

> **Odoo 19 Note**: JavaScript testing now uses the **Hoot** framework (replaces QUnit).
> For JS tests, use `@odoo/hoot` imports instead of QUnit.

### Test Structure

```
my_module/
├── __manifest__.py
├── models/
├── tests/
│   ├── __init__.py
│   ├── test_models.py
│   ├── test_security.py
│   ├── test_controllers.py
│   └── common.py
```

---

## Unit Testing

### 1. Basic Test Class

```python
# tests/__init__.py
from . import test_models
from . import test_security
```

```python
# tests/test_models.py
from odoo.tests import TransactionCase
from odoo.exceptions import ValidationError

class TestProduct(TransactionCase):
    """Test Product model"""
    
    def setUp(self):
        """Set up test data"""
        super().setUp()
        
        # Create test data
        self.Product = self.env['product.product']
        self.product = self.Product.create({
            'name': 'Test Product',
            'list_price': 100.0,
        })
    
    def test_product_creation(self):
        """Test product creation"""
        self.assertTrue(self.product.exists())
        self.assertEqual(self.product.name, 'Test Product')
        self.assertEqual(self.product.list_price, 100.0)
    
    def test_price_validation(self):
        """Test price must be positive"""
        with self.assertRaises(ValidationError):
            self.Product.create({
                'name': 'Invalid Product',
                'list_price': -10.0,
            })
    
    def test_price_update(self):
        """Test price update"""
        self.product.list_price = 150.0
        self.assertEqual(self.product.list_price, 150.0)
    
    def tearDown(self):
        """Clean up after test"""
        super().tearDown()
        # Cleanup is automatic with TransactionCase
```

### 2. Test Computed Fields

```python
class TestSaleOrder(TransactionCase):
    
    def setUp(self):
        super().setUp()
        
        self.partner = self.env['res.partner'].create({
            'name': 'Test Customer',
        })
        
        self.product = self.env['product.product'].create({
            'name': 'Test Product',
            'list_price': 100.0,
        })
        
        self.order = self.env['sale.order'].create({
            'partner_id': self.partner.id,
        })
    
    def test_order_total_computation(self):
        """Test order total is computed correctly"""
        # Add order line
        self.env['sale.order.line'].create({
            'order_id': self.order.id,
            'product_id': self.product.id,
            'product_uom_qty': 2,
            'price_unit': 100.0,
        })
        
        # Check computed total
        self.assertEqual(self.order.amount_untaxed, 200.0)
    
    def test_order_line_subtotal(self):
        """Test order line subtotal computation"""
        line = self.env['sale.order.line'].create({
            'order_id': self.order.id,
            'product_id': self.product.id,
            'product_uom_qty': 3,
            'price_unit': 50.0,
        })
        
        self.assertEqual(line.price_subtotal, 150.0)
```

### 3. Test Constraints

```python
class TestProductConstraints(TransactionCase):
    
    def setUp(self):
        super().setUp()
        self.Product = self.env['product.product']
    
    def test_unique_barcode(self):
        """Test barcode must be unique"""
        # Create first product
        self.Product.create({
            'name': 'Product 1',
            'barcode': '123456',
        })
        
        # Try to create duplicate barcode
        with self.assertRaises(ValidationError):
            self.Product.create({
                'name': 'Product 2',
                'barcode': '123456',
            })
    
    def test_name_required(self):
        """Test name is required"""
        with self.assertRaises(ValidationError):
            self.Product.create({
                'list_price': 100.0,
            })
```

### 4. Test Onchange Methods

```python
class TestProductOnchange(TransactionCase):
    
    def test_product_onchange(self):
        """Test product onchange in sale order line"""
        product = self.env['product.product'].create({
            'name': 'Test Product',
            'list_price': 99.99,
        })
        
        line = self.env['sale.order.line'].new({
            'product_id': product.id,
        })
        
        # Trigger onchange
        line._onchange_product_id()
        
        # Check price is set from product
        self.assertEqual(line.price_unit, 99.99)
```

---

## Integration Testing

### 1. Test Workflows

```python
class TestSaleWorkflow(TransactionCase):
    
    def setUp(self):
        super().setUp()
        
        self.partner = self.env['res.partner'].create({
            'name': 'Test Customer',
        })
        
        self.product = self.env['product.product'].create({
            'name': 'Test Product',
            'list_price': 100.0,
        })
    
    def test_sale_order_workflow(self):
        """Test complete sale order workflow"""
        # Create quotation
        order = self.env['sale.order'].create({
            'partner_id': self.partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 2,
            })],
        })
        
        # Check initial state
        self.assertEqual(order.state, 'draft')
        
        # Confirm order
        order.action_confirm()
        self.assertEqual(order.state, 'sale')
        
        # Create invoice
        invoice = order._create_invoices()
        self.assertTrue(invoice.exists())
        self.assertEqual(invoice.amount_total, order.amount_total)
        
        # Confirm invoice
        invoice.action_post()
        self.assertEqual(invoice.state, 'posted')
```

### 2. Test Multi-Model Interactions

```python
class TestInventoryFlow(TransactionCase):
    
    def setUp(self):
        super().setUp()
        
        self.warehouse = self.env['stock.warehouse'].search([], limit=1)
        self.location = self.warehouse.lot_stock_id
        
        self.product = self.env['product.product'].create({
            'name': 'Test Product',
            'type': 'product',
        })
    
    def test_stock_movement(self):
        """Test stock movement creation and validation"""
        # Create stock move
        move = self.env['stock.move'].create({
            'name': 'Test Move',
            'product_id': self.product.id,
            'product_uom_qty': 10,
            'product_uom': self.product.uom_id.id,
            'location_id': self.env.ref('stock.stock_location_suppliers').id,
            'location_dest_id': self.location.id,
        })
        
        # Confirm move
        move._action_confirm()
        self.assertEqual(move.state, 'confirmed')
        
        # Set quantity done
        move.quantity_done = 10
        
        # Validate move
        move._action_done()
        self.assertEqual(move.state, 'done')
        
        # Check stock quantity
        quant = self.env['stock.quant'].search([
            ('product_id', '=', self.product.id),
            ('location_id', '=', self.location.id),
        ])
        self.assertEqual(quant.quantity, 10)
```

### 3. HTTP Controller Testing

```python
from odoo.tests import HttpCase

class TestWebController(HttpCase):
    
    def test_product_page(self):
        """Test product page loads correctly"""
        product = self.env['product.product'].create({
            'name': 'Test Product',
            'website_published': True,
        })
        
        # Make HTTP request
        response = self.url_open(f'/shop/product/{product.id}')
        
        # Check response
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Test Product', response.content)
    
    def test_api_endpoint(self):
        """Test JSON API endpoint"""
        # Authenticate
        self.authenticate('admin', 'admin')
        
        # Make JSON-RPC call
        response = self.url_open(
            '/api/products',
            data=json.dumps({'limit': 10}),
            headers={'Content-Type': 'application/json'}
        )
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('products', data)
```

---

## Test Data

### 1. Common Test Data

```python
# tests/common.py
from odoo.tests import TransactionCase

class TestCommon(TransactionCase):
    """Common test data and utilities"""
    
    @classmethod
    def setUpClass(cls):
        """Set up common test data"""
        super().setUpClass()
        
        # Create test partner
        cls.partner = cls.env['res.partner'].create({
            'name': 'Test Partner',
            'email': 'test@example.com',
            'phone': '+1234567890',
        })
        
        # Create test products
        cls.product_a = cls.env['product.product'].create({
            'name': 'Product A',
            'list_price': 100.0,
        })
        
        cls.product_b = cls.env['product.product'].create({
            'name': 'Product B',
            'list_price': 200.0,
        })
        
        # Create test user
        cls.test_user = cls.env['res.users'].create({
            'name': 'Test User',
            'login': 'testuser',
            'email': 'testuser@example.com',
            'groups_id': [(6, 0, [
                cls.env.ref('base.group_user').id,
                cls.env.ref('sales_team.group_sale_salesman').id,
            ])],
        })
```

```python
# tests/test_with_common.py
from .common import TestCommon

class TestSaleWithCommon(TestCommon):
    """Test using common data"""
    
    def test_create_order(self):
        """Test order creation with common data"""
        order = self.env['sale.order'].create({
            'partner_id': self.partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product_a.id,
                'product_uom_qty': 1,
            })],
        })
        
        self.assertEqual(order.partner_id, self.partner)
        self.assertEqual(len(order.order_line), 1)
```

### 2. Demo Data for Tests

```xml
<!-- tests/data/test_data.xml -->
<odoo>
    <data noupdate="1">
        <!-- Test categories -->
        <record id="test_category_1" model="product.category">
            <field name="name">Test Category 1</field>
        </record>
        
        <!-- Test products -->
        <record id="test_product_1" model="product.product">
            <field name="name">Test Product 1</field>
            <field name="categ_id" ref="test_category_1"/>
            <field name="list_price">100.0</field>
        </record>
    </data>
</odoo>
```

---

## Test Coverage

### 1. Run Tests with Coverage

```bash
# Install coverage
pip install coverage

# Run tests with coverage
coverage run --source=addons/my_module odoo-bin -d test_db --test-enable --stop-after-init -i my_module

# Generate coverage report
coverage report
coverage html

# View HTML report
open htmlcov/index.html
```

### 2. Coverage Configuration

```ini
# .coveragerc
[run]
source = addons/my_module
omit = 
    */tests/*
    */migrations/*
    */__init__.py

[report]
exclude_lines =
    pragma: no cover
    def __repr__
    raise AssertionError
    raise NotImplementedError
    if __name__ == .__main__.:
```

### 3. Test Coverage Assertions

```python
class TestCoverage(TransactionCase):
    
    def test_all_methods_covered(self):
        """Ensure all public methods are tested"""
        model = self.env['product.product']
        
        # Get all public methods
        public_methods = [
            method for method in dir(model)
            if not method.startswith('_') and callable(getattr(model, method))
        ]
        
        # Check each method has tests
        for method in public_methods:
            # Your coverage check logic
            pass
```

---

## Mocking & Patching

### 1. Mock External API Calls

```python
from unittest.mock import patch, MagicMock

class TestExternalAPI(TransactionCase):
    
    @patch('requests.get')
    def test_fetch_exchange_rate(self, mock_get):
        """Test fetching exchange rate from external API"""
        # Mock API response
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'rate': 1.2345
        }
        mock_get.return_value = mock_response
        
        # Call method that uses API
        rate = self.env['res.currency']._fetch_exchange_rate('USD', 'EUR')
        
        # Verify
        self.assertEqual(rate, 1.2345)
        mock_get.assert_called_once()
```

### 2. Patch Odoo Methods

```python
class TestWithPatch(TransactionCase):
    
    def test_with_patched_method(self):
        """Test with patched Odoo method"""
        with patch.object(
            type(self.env['product.product']),
            '_compute_price',
            return_value=999.99
        ):
            product = self.env['product.product'].create({
                'name': 'Test Product',
            })
            
            # Method is patched
            self.assertEqual(product._compute_price(), 999.99)
```

### 3. Mock Time

```python
from freezegun import freeze_time
from datetime import datetime

class TestWithTime(TransactionCase):
    
    @freeze_time("2024-01-15 10:00:00")
    def test_date_dependent_logic(self):
        """Test logic that depends on current date"""
        order = self.env['sale.order'].create({
            'partner_id': self.partner.id,
        })
        
        # Date is frozen
        self.assertEqual(
            order.date_order.date(),
            datetime(2024, 1, 15).date()
        )
```

---

## CI/CD Integration

### 1. GitHub Actions

```yaml
# .github/workflows/tests.yml
name: Odoo Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo
          POSTGRES_DB: postgres
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install coverage
      
      - name: Run tests
        env:
          PGHOST: localhost
          PGPORT: 5432
          PGUSER: odoo
          PGPASSWORD: odoo
        run: |
          coverage run odoo-bin -d test_db --test-enable --stop-after-init -i my_module
          coverage report
          coverage xml
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          file: ./coverage.xml
```

### 2. GitLab CI

```yaml
# .gitlab-ci.yml
image: python:3.10

services:
  - postgres:15

variables:
  POSTGRES_DB: test_db
  POSTGRES_USER: odoo
  POSTGRES_PASSWORD: odoo

before_script:
  - pip install -r requirements.txt
  - pip install coverage

test:
  stage: test
  script:
    - coverage run odoo-bin -d test_db --test-enable --stop-after-init -i my_module
    - coverage report
    - coverage html
  artifacts:
    paths:
      - htmlcov/
  coverage: '/TOTAL.*\s+(\d+%)$/'
```

### 3. Pre-commit Hooks

```yaml
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      - id: odoo-tests
        name: Run Odoo Tests
        entry: python odoo-bin -d test_db --test-enable --stop-after-init -i my_module
        language: system
        pass_filenames: false
```

---

## Best Practices

### 1. Test Organization

```python
class TestProductModel(TransactionCase):
    """
    Test Product model
    
    Test cases:
    - Creation and validation
    - Computed fields
    - Constraints
    - Business logic
    """
    
    @classmethod
    def setUpClass(cls):
        """Set up class-level data (runs once)"""
        super().setUpClass()
        cls.Product = cls.env['product.product']
    
    def setUp(self):
        """Set up test-level data (runs before each test)"""
        super().setUp()
        self.product = self.Product.create({
            'name': 'Test Product',
        })
    
    def test_01_creation(self):
        """Test product creation"""
        pass
    
    def test_02_validation(self):
        """Test product validation"""
        pass
    
    def test_03_computed_fields(self):
        """Test computed fields"""
        pass
```

### 2. Assertion Best Practices

```python
class TestAssertions(TransactionCase):
    
    def test_with_good_assertions(self):
        """Use specific assertions"""
        product = self.env['product.product'].create({
            'name': 'Test',
            'list_price': 100.0,
        })
        
        # ✅ GOOD: Specific assertions
        self.assertTrue(product.exists())
        self.assertEqual(product.name, 'Test')
        self.assertAlmostEqual(product.list_price, 100.0, places=2)
        
        # ✅ GOOD: Check collections
        self.assertIn(product, self.env['product.product'].search([]))
        self.assertEqual(len(product.taxes_id), 0)
        
        # ✅ GOOD: Check exceptions
        with self.assertRaises(ValidationError) as cm:
            product.list_price = -10
        self.assertIn('price', str(cm.exception))
```

### 3. Test Independence

```python
class TestIndependence(TransactionCase):
    """Each test should be independent"""
    
    def test_01_first_test(self):
        """First test"""
        product = self.env['product.product'].create({
            'name': 'Product 1',
        })
        # Don't rely on this data in other tests
    
    def test_02_second_test(self):
        """Second test - independent from first"""
        # Create own data
        product = self.env['product.product'].create({
            'name': 'Product 2',
        })
```

---

## Ví Dụ Thực Tế

### 1. Test Complex Business Logic

```python
class TestDiscountCalculation(TransactionCase):
    
    def setUp(self):
        super().setUp()
        
        self.partner = self.env['res.partner'].create({
            'name': 'VIP Customer',
        })
        
        self.product = self.env['product.product'].create({
            'name': 'Premium Product',
            'list_price': 1000.0,
        })
    
    def test_volume_discount(self):
        """Test volume discount calculation"""
        order = self.env['sale.order'].create({
            'partner_id': self.partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 10,  # Volume discount
                'price_unit': 1000.0,
            })],
        })
        
        # Apply volume discount
        order._apply_volume_discount()
        
        # Check discount applied
        line = order.order_line[0]
        self.assertEqual(line.discount, 10.0)  # 10% discount
        self.assertEqual(line.price_subtotal, 9000.0)
```

### 2. Test Security Rules

```python
class TestSecurity(TransactionCase):
    
    def setUp(self):
        super().setUp()
        
        # Create test users
        self.user_sales = self.env['res.users'].create({
            'name': 'Sales User',
            'login': 'sales',
            'groups_id': [(6, 0, [
                self.env.ref('sales_team.group_sale_salesman').id,
            ])],
        })
        
        self.user_manager = self.env['res.users'].create({
            'name': 'Sales Manager',
            'login': 'manager',
            'groups_id': [(6, 0, [
                self.env.ref('sales_team.group_sale_manager').id,
            ])],
        })
    
    def test_salesman_cannot_delete_orders(self):
        """Test salesman cannot delete confirmed orders"""
        order = self.env['sale.order'].create({
            'partner_id': self.env.ref('base.res_partner_1').id,
        })
        order.action_confirm()
        
        # Try to delete as salesman
        with self.assertRaises(AccessError):
            order.sudo(self.user_sales).unlink()
    
    def test_manager_can_delete_orders(self):
        """Test manager can delete orders"""
        order = self.env['sale.order'].create({
            'partner_id': self.env.ref('base.res_partner_1').id,
        })
        
        # Manager can delete
        order.sudo(self.user_manager).unlink()
        self.assertFalse(order.exists())
```

### 3. Test Performance

```python
import time

class TestPerformance(TransactionCase):
    
    def test_bulk_creation_performance(self):
        """Test bulk creation is efficient"""
        start = time.time()
        
        # Create 1000 products
        products = self.env['product.product'].create([
            {'name': f'Product {i}', 'list_price': i}
            for i in range(1000)
        ])
        
        duration = time.time() - start
        
        # Should complete in reasonable time
        self.assertLess(duration, 5.0, 'Bulk creation too slow')
        self.assertEqual(len(products), 1000)
```

---

## 🎯 Testing Checklist

Khi viết tests, đảm bảo:

- [ ] Test coverage > 80%
- [ ] All public methods tested
- [ ] Edge cases covered
- [ ] Error cases tested
- [ ] Security rules tested
- [ ] Computed fields tested
- [ ] Constraints tested
- [ ] Workflows tested end-to-end
- [ ] Tests are independent
- [ ] Tests run quickly
- [ ] Good test names (descriptive)
- [ ] Proper assertions used

---

## 📚 Tài Liệu Tham Khảo

- [Odoo Testing Documentation](https://www.odoo.com/documentation/19.0/developer/reference/backend/testing.html)
- [Python unittest](https://docs.python.org/3/library/unittest.html)
- [Coverage.py](https://coverage.readthedocs.io/)
- [Mock Documentation](https://docs.python.org/3/library/unittest.mock.html)
