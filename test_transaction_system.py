import unittest
from transaction_management_system import Account, TransactionManagementSystem


class TestTransactionManagementSystem(unittest.TestCase):
    def setUp(self) -> None:
        self.system = TransactionManagementSystem()
        self.acc1 = Account(1001, "Rohit Sharma", 12000.0)
        self.acc2 = Account(1002, "Harshit Verma", 100000.0)
        self.system.accounts.extend([self.acc1, self.acc2])

    def test_find_account(self) -> None:
        self.assertEqual(self.system.find_account(1001), self.acc1)
        self.assertIsNone(self.system.find_account(9999))

    def test_deposit(self) -> None:
        self.assertTrue(self.acc1.deposit(40000.0))
        self.assertEqual(self.acc1.balance, 52000.0)
        self.assertIn("Deposited Rs. 40000.00", self.acc1.transactions)
        self.assertFalse(self.acc1.deposit(-100.0))

    def test_withdraw(self) -> None:
        self.assertTrue(self.acc1.withdraw(2000.0))
        self.assertEqual(self.acc1.balance, 10000.0)
        self.assertFalse(self.acc1.withdraw(50000.0))
        self.assertEqual(self.acc1.balance, 10000.0)

    def test_transfer(self) -> None:
        self.assertTrue(self.acc1.transfer(self.acc2, 5000.0))
        self.assertEqual(self.acc1.balance, 7000.0)
        self.assertEqual(self.acc2.balance, 105000.0)
        self.assertIn("Transferred Rs. 5000.00 to Account 1002", self.acc1.transactions)
        self.assertIn("Received Rs. 5000.00 from Account 1001", self.acc2.transactions)

    def test_transfer_insufficient_funds(self) -> None:
        self.assertFalse(self.acc1.transfer(self.acc2, 50000.0))
        self.assertEqual(self.acc1.balance, 12000.0)
        self.assertEqual(self.acc2.balance, 100000.0)


if __name__ == "__main__":
    unittest.main()
