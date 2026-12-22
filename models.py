# OOP Hierarchy: Transaction -> Income / Expense
# FinanceTracker = Library Manager

class Transaction:
    def __init__(self, id, date, category, amount, description=""):
        self.id = id
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.description = description

    def to_dict(self):
        return {
            "id": self.id,
            "date": self.date,
            "category": self.category,
            "amount": self.amount,
            "type": self.type,
            "description": self.description
        }

    def __repr__(self):
        return f"{self.type} - {self.category}: {self.amount}"

class Income(Transaction):
    type = "income"

class Expense(Transaction):
    type = "expense"

class FinanceTracker:
    """LibraryManager - manages all transactions like library books"""
    def __init__(self):
        self.transactions = []

    def add(self, txn: Transaction):
        if not isinstance(txn, Transaction):
            raise TypeError("Only Transaction allowed")
        if txn.amount <= 0:
            raise ValueError("Amount must be > 0")
        self.transactions.append(txn)

    def get_all(self, limit=100):
        return [t.to_dict() for t in self.transactions[:limit]]

    def filter_by_category(self, category):
        return [t for t in self.transactions if t.category.lower() == category.lower()]

    def summary(self):
        income = sum(t.amount for t in self.transactions if isinstance(t, Income))
        expense = sum(t.amount for t in self.transactions if isinstance(t, Expense))
        by_cat = {}
        for t in self.transactions:
            by_cat[t.category] = by_cat.get(t.category, 0) + t.amount
        return {
            "total_records": len(self.transactions),
            "total_income": round(income, 2),
            "total_expense": round(expense, 2),
            "balance": round(income - expense, 2),
            "by_category": {k: round(v, 2) for k, v in by_cat.items()}
        }

    def load_from_dicts(self, rows):
        for r in rows:
            try:
                if not r.get('amount') or not r.get('category'):
                    continue
                if r.get('type','expense').lower() == 'income':
                    obj = Income(r.get('id',0), r.get('date','2026-01-01'), r['category'], r['amount'], r.get('description',''))
                else:
                    obj = Expense(r.get('id',0), r.get('date','2026-01-01'), r['category'], r['amount'], r.get('description',''))
                self.add(obj)
            except (ValueError, TypeError):
                continue
