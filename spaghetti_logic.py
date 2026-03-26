"""Data processing module with clean code principles applied."""

PRICE_MULTIPLIER = 1.15
LOG_FILE = "log.txt"


def calculate_adjusted_price(base_price: float, multiplier: float = PRICE_MULTIPLIER) -> float:
    """
    Calculate adjusted price by multiplying base price with a multiplier.
    
    Args:
        base_price: The original price to adjust
        multiplier: The adjustment multiplier (default: 1.15)
        
    Returns:
        The adjusted price as a float
    """
    return base_price * multiplier


def format_price_message(price: float) -> str:
    """
    Format a price value as a display message.
    
    Args:
        price: The price value to format
        
    Returns:
        A formatted string displaying the price
    """
    return f"Total: {price:.2f}"


def display_price(message: str) -> None:
    """
    Display a price message to the console.
    
    Args:
        message: The message to display
    """
    print(message)


def log_results(results: list, filename: str = LOG_FILE) -> None:
    """
    Write results to a log file.
    
    Args:
        results: List of results to log
        filename: Path to log file (default: "log.txt")
    """
    with open(filename, "a") as f:
        f.write(str(results) + "\n")


def process_data(data: list, multiplier: float = PRICE_MULTIPLIER) -> list:
    """
    Process a list of prices with adjustments and logging.
    
    This function:
    1. Adjusts each price by the multiplier
    2. Collects adjusted prices
    3. Logs results to file
    
    Args:
        data: List of price values to process
        multiplier: Price adjustment multiplier (default: 1.15)
        
    Returns:
        List of adjusted prices
    """
    adjusted_prices = []
    
    for price in data:
        adjusted_price = calculate_adjusted_price(price, multiplier)
        adjusted_prices.append(adjusted_price)
        
        price_message = format_price_message(adjusted_price)
        display_price(price_message)
    
    log_results(adjusted_prices)
    
    return adjusted_prices
