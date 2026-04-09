---
name: odoo-testing
description: Hướng dẫn testing trong Odoo 19 - unit tests, integration tests, test coverage, và CI/CD. Use when the user asks to write tests, run test suite, or setup CI/CD for Odoo 19 modules.
---

# Odoo 19 Testing

## Goal
Giúp agent viết và chạy tests cho Odoo 19 modules: unit tests, integration tests, HTTP tests.

## When to use this skill
- "viết test", "write test", "unit test"
- "test case", "integration test"
- "chạy test", "run test"
- "CI/CD", "test coverage"

## Instructions

### 1. Unit Test
```python
from odoo.tests import TransactionCase

class TestMyModel(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env['res.partner'].create({'name': 'Test'})
        cls.record = cls.env['my.model'].create({
            'name': 'Test Record',
            'partner_id': cls.partner.id,
        })

    def test_create(self):
        self.assertEqual(self.record.name, 'Test Record')
        self.assertEqual(self.record.state, 'draft')

    def test_confirm(self):
        self.record.action_confirm()
        self.assertEqual(self.record.state, 'confirmed')

    def test_constraint(self):
        from odoo.exceptions import ValidationError
        with self.assertRaises(ValidationError):
            self.record.write({'quantity': -1})
```

### 2. Security Test
```python
from odoo.exceptions import AccessError

class TestSecurity(TransactionCase):
    def test_user_cannot_delete(self):
        user = self.env['res.users'].create({
            'name': 'Test', 'login': 'test',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id])]
        })
        with self.assertRaises(AccessError):
            self.record.with_user(user).unlink()
```

### 3. HTTP Test
```python
from odoo.tests import HttpCase, tagged

@tagged('post_install', '-at_install')
class TestUI(HttpCase):
    def test_portal_page(self):
        self.url_open('/my/records')

    def test_tour(self):
        self.start_tour('/web', 'my_module_tour', login='admin')
```

### 4. Running Tests
```bash
# Run all tests for module
./odoo-bin -d testdb -i my_module --test-enable --stop-after-init

# Run specific test class
./odoo-bin -d testdb --test-tags my_module

# Run with specific tags
./odoo-bin -d testdb --test-tags /my_module:TestMyModel
```

### 5. Test File Structure
```
tests/
├── __init__.py       # from . import test_my_model
├── test_my_model.py
├── test_security.py
└── test_ui.py
```

## Constraints
- Test files PHẢI bắt đầu bằng `test_`.
- Dùng `TransactionCase` (rollback) cho unit tests, `HttpCase` cho UI tests.
- `setUpClass` dùng `@classmethod` và gọi `super().setUpClass()`.

## Best practices
- Tag tests: `@tagged('post_install', '-at_install')` cho tests cần module installed.
- Dùng `with self.assertRaises()` cho expected errors.
- Đọc `resources/reference.md` cho data generators, mocking, CI/CD setup.
