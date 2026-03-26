"""
AWS bağlantı modülü - Güvenli credential yönetimi
"""
import os
from typing import Optional


def get_aws_secret_key() -> Optional[str]:
    """
    AWS Secret Key'i güvenli şekilde environment variable'dan alır.

    Returns:
        AWS secret key veya None (eğer tanımlanmamışsa)
    """
    return os.getenv('AWS_SECRET_ACCESS_KEY')


def connect() -> None:
    """
    AWS servisine güvenli bağlantı kurar.
    """
    secret_key = get_aws_secret_key()

    if not secret_key:
        print("HATA: AWS_SECRET_ACCESS_KEY environment variable tanımlanmamış!")
        print("Lütfen şu komutla ayarlayın: export AWS_SECRET_ACCESS_KEY='your-key-here'")
        return

    # Güvenlik için sadece key'in ilk 4 karakterini göster
    masked_key = secret_key[:4] + "..." if len(secret_key) > 4 else "***"
    print(f"AWS bağlantısı kuruluyor. Key: {masked_key}")


# Örnek kullanım (gerçek uygulamada environment variable'ı ayarlayın)
if __name__ == "__main__":
    connect()
