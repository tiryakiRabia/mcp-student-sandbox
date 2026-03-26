def average_ratios(numbers):
    """
    Calculate the average of ratios (100 / number) for non-zero numbers.
    
    Args:
        numbers: List of numeric values to process
        
    Returns:
        Average of the ratios (100 / non-zero_number)
        
    Raises:
        ValueError: If all numbers are zero or list is empty
    """
    valid_ratios = []
    
    for num in numbers:
        # Skip zero values to avoid ZeroDivisionError
        if num == 0:
            continue
        valid_ratios.append(100 / num)
    
    # Handle edge case: all zeros or empty list
    if not valid_ratios:
        raise ValueError("Cannot calculate average: no valid (non-zero) numbers in the list")
    
    return sum(valid_ratios) / len(valid_ratios)


# Test with proper error handling
try:
    result = average_ratios([10, 5, 0])
    print(f"✓ Sonuç başarılı: {result:.2f}")
except ValueError as e:
    print(f"✗ Hata: {e}")
