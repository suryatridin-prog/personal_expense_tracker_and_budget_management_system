class FileNotFoundError(Exception):
    """Exception raised when a file is not found."""
    pass

class userNotFoundError(Exception):
    """Exception raised when a user is not found."""
    pass

class InvalidTransactionError(Exception):
    """Exception raised for invalid transaction operations."""
    pass

class InvalidBudgetError(Exception):
    """Exception raised when the budget is not set."""
    pass