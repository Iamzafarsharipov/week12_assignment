from abc import abstractmethod, ABC

class Package(ABC):
    def __init__(self, subscriber):
        self.subscriber = subscriber
    
    @abstractmethod
    def amount(self):
        pass

class Small(Package):
    def amount(self):
        return 10_000

class Medium(Package):
    def amount(self):
        return 30_000

class Large(Package):
    def amount(self): 
        return 70_000

class Receipt(ABC):
    @abstractmethod
    def write(self, topups: list[Package]): pass

class TextReceipt(Receipt):
    def write(self, topups: list[Package]):
        lines = ["--- OFFICIAL RECEIPT ---"]
        for t in topups:
            lines.append(f"SUBSCRIBER: {t.subscriber} | AMT: {t.amount()} UZS")
        return "\n".join(lines)

class Confirmation(ABC):
    @abstractmethod
    def confirm(self, topups: list[Package]): pass

class SmsConfirmation(Confirmation):
    def confirm(self, topups):
        for t in topups:
            print(f"[SMS → {t.subscriber}] +{t.amount()} confirmed.")

class TelegramConfirmation(Confirmation):
    def confirm(self, topups):
        for t in topups:
            print(f"[Telegram → {t.subscriber}] +{t.amount()} confirmed.")


class TopupService:
    def __init__(self):
        self.topups = []

    def add(self, package: Package):
        self.topups.append(package)

    def run(self, receipt_strategy: Receipt, confirmation_strategies: list[Confirmation]):
        print(receipt_strategy.write(self.topups))
        print("-" * 30)
        
        for strategy in confirmation_strategies:
            strategy.confirm(self.topups)

carrier = TopupService()
carrier.add(Small("Peter"))
carrier.add(Medium("Natasha"))
carrier.add(Large("Zafar"))

carrier.run(TextReceipt(), [SmsConfirmation(), TelegramConfirmation()])