import logging
from typing import Optional

# [Pastikan import logging ada di awal file]

# Konfigurasi dasar: Semua log level INFO ke atas akan ditampilkan
# Format: Waktu - Level - Nama Kelas/Fungsi - Pesan
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(name)s - %(message)s'
)

# Tambahkan logger untuk kelas yang akan kita gunakan
LOGGER = logging.getLogger('checkout')

# Placeholder classes untuk demonstrasi
class Order:
    def __init__(self, customer_name: str, total_price: float):
        self.customer_name = customer_name
        self.total_price = total_price
        self.status = "pending"

class IPaymentProcessor:
    def process(self, order: Order) -> bool:
        """Interface untuk proses pembayaran"""
        pass

class INotificationService:
    def send(self, order: Order) -> bool:
        """Interface untuk layanan notifikasi"""
        pass

class Checkout:
    """
    Kelas untuk menangani proses checkout pesanan.
    
    Kelas ini memasukkan logika pembayaran dan notifikasi (memenuhi SRP).
    """
    
    def __init__(self, payment_processor: IPaymentProcessor, notifier: INotificationService):
        """
        Menginisialisasi CheckoutService dengan dependensi yang diperlukan.
        
        Args:
            payment_processor (IPaymentProcessor): Implementasi interface pembayaran.
            notifier (INotificationService): Implementasi interface notifikasi.
        """
        self.payment_processor = payment_processor
        self.notifier = notifier
        
    def run_checkout(self, order: Order) -> bool:
        """
        Menjalankan proses checkout dan memvalidasi pembayaran.
        
        Args:
            order (Order): Objek pesanan yang akan diproses.
            
        Returns:
            bool: True jika checkout sukses, False gagal.
        """
        LOGGER.info(f"Memulai checkout untuk {order.customer_name}. Total: {order.total_price}")
        
        payment_success = self.payment_processor.process(order)

        if payment_success:
            order.status = "paid"
            self.notifier.send(order)
            LOGGER.info(f"Checkout Sukses. Status pesanan: PAID.")
            return True
        else:
            # Tambahan: level ERROR/WARNING untuk masalah
            LOGGER.error(f"Pembayaran gagal. Transaksi dibatalkan.")
            return False
